# Scrutiny 03: the preserved normal-chain construction

## Result and scope

**One preserved source construction can be evaluated parametrically: the infinite nearest-neighbor readable normal chain in ER TimeShell Integration §6, B4–B6.** It supplies a spatial operator, a readable spacing and an exact scalar boundary response. Its own provenance calls the spacing/scaling a chosen continuum demonstration. It does not supply an evaluated native gravitational projector, classical tensor Time-Shell map or calibrated duration per native update. No complete physical native-to-GR instance is therefore certified here. [P1–P2]

The concrete advance over Scrutiny 02 is an evaluation of that construction's operator symbols, exact clock-compatibility locus, gapless finite-time approximation bound, sharp point-readout constant and uniform boundary-response error. The independent target is a declared scalar normal-wave comparison. No tangential tensor relation is added, and no quantum image isometry is identified with a classical metric map.

The source's exact sine law, the checkpoint's N3–N5 invariant/transfer map and B4–B6 boundary resolvent, and Scrutiny 02's general compatibility/readout theorems are credited prerequisites. The calculations below refine and apply them. They are not newly discovered physical laws. Frozen source files remain unchanged. [N1, P1, R02]

## 1. Provenance of the selected data

| Item | Actual status in this calculation |
|---|---|
| \(L_{\rm ER}f_i=\sum_jW_{ij}(f_i-f_j)\), native recurrence and exact sine dispersion | Operative QMO r04a RP28 source definition. Its domain is admitted gravitational-helicon amplitudes; arbitrary graph scalars are not admitted by this calculation. [N1] |
| Infinite nearest-neighbor normal chain, readable spacing \(\ell>0\), positive tangential spectral parameter \(p\) | Explicit preserved comparison construction, B4–B6. It is not a recovered embedding of native 3+1+1 into a normal spacetime coordinate. [P1–P2] |
| Uniform native edge coefficient \(w>0\), \(r^2=c_A^2w\) | Parameterized specialization of the native Laplacian to the preserved chain shape. The inspected sources do not select its physical numerical value or establish its gravitational admission. |
| Independent normal-wave target speed \(c>0\), candidate clock step \(h>0\) | Comparison inputs. The readable vacuum-wave framework is present in manuscript §63.2; a calibrated \(h\) is not recovered. [M2, N1] |
| Fourier interpolation \(J_\ell\) | Explicit classical comparison map defined below, not an evaluated native Time-Shell operator. |
| On-site scalar observation | The observation used by the preserved B4 boundary calculation. Its normalization is retained explicitly; it is not promoted to a full metric readout. [P1] |
| Numerical values in the checks | Illustrative dimensionless choices testing the proved statements, not physical source parameters. |

The active installation preserves prior checkpoints as reference constructions and excludes guessed microscopic clocks and tensor generators from installed original physics. Its more recent qualified operator closures are left intact. [N2]

## 2. One chain, two separately specified operators

Let \(S\) shift the node index on \(\mathbb Z\), and set

\[
L_0=2I-S-S^*,\qquad L_\ell=\ell^{-2}L_0,
\qquad A_r=r^2L_0,\qquad r=c_A\sqrt w>0.
\tag{C1}
\]

The spatial symbol of \(L_\ell\) is exactly the one already used in B4. The native identification \(A_r=c_A^2wL_0\) is the stated uniform-weight specialization; it does not equate \(c_A\) numerically with a measured propagation speed. The forced native recurrence, with the source checkpoint's declared modal probe, is

\[
q_{n+1}-2q_n+q_{n-1}+A_rq_n=f_n.
\tag{C2}
\]

For convenient dimensional comparison, use the Hilbert norm
\(\|q\|_\ell^2=\ell\sum_j|q_j|^2\). This constant rescaling of the amplitude norm leaves the recurrence and invariant identities unchanged. Define a classical isometry to the band-limited subspace of \(L^2(\mathbb R)\) by

\[
\widehat{J_\ell q}(k)=
\frac{\ell}{\sqrt{2\pi}}\sum_jq_j e^{-ij\ell k},
\qquad |k|\le\pi/\ell,
\tag{C3}
\]

with zero Fourier transform outside that interval. The series is understood in \(L^2\); its band-limited inverse Fourier transform has well-defined continuous sample values. Fourier series and Plancherel give \(\|J_\ell q\|_{L^2}=\|q\|_\ell\) and \((J_\ell q)(j\ell)=q_j\). These are properties of the explicitly chosen interpolation, not recovered properties of the physical Time Shell.

Independently specify

\[
\ddot y+By=0,\qquad B=c^2(-\partial_x^2),
\qquad t_n=nh.
\tag{C4}
\]

This is the scalar normal-direction wave comparison, with no asserted tensor reconstruction. Its generator is fixed by the readable wave equation and its stated band-limited domain, not defined through an inverse sine of \(A_r\). [M2] With \(\theta=\ell k\) and \(\sigma=ch/\ell\), the two dimensionless recurrence symbols are

\[
a_r(\theta)=4r^2\sin^2(\theta/2),\qquad
a_t(\theta)=4\sin^2(\sigma\theta/2).
\tag{C5}
\]

Thus Scrutiny 02's actual compatibility residual is the Fourier multiplier

\[
\Delta_{r,\sigma}(\theta)
=4\sin^2(\sigma\theta/2)-4r^2\sin^2(\theta/2).
\tag{C6}
\]

Both the clock ratio and the residual are now explicit. Native depth has not been assigned a physical duration by assertion.

## 3. Exact compatibility and the necessary leading clock relation

**Exact-band proposition.** For \(r,\sigma>0\), (C6) vanishes on any nonempty open interval of Fourier modes if and only if

\[
r=1,\qquad \sigma=1,
\quad\text{equivalently}\quad c_A^2w=1,\quad h=\ell/c.
\tag{C7}
\]

**Proof.** The residual is real analytic. Vanishing on an interval makes it identically zero. Its first two nonzero possible Taylor coefficients are

\[
\Delta_{r,\sigma}(\theta)
=(\sigma^2-r^2)\theta^2+
\frac{r^2-\sigma^4}{12}\theta^4+O(\theta^6).
\tag{C8}
\]

Consequently \(\sigma=r\), then \(r^2(1-r^2)=0\). Positivity gives (C7); substitution proves sufficiency. This is an interval result, not a statement that one isolated Fourier mode cannot be matched with a different clock.

For \(r=\sigma=1\) and \(|\theta|\le\Theta<\pi\), the principal native phase is exactly \(|\theta|\). The independently specified wave and the recurrence therefore have identical samples for matching two-slice data. The velocity reconstruction multiplier \(\sqrt B/\sin(h\sqrt B)\) is interpreted continuously as \(1/h\) at zero frequency and is bounded on this upper-cutoff band. The Nyquist endpoint is excluded. This exact sampled comparison does not make the finite-spacing boundary resolvent equal to its continuum limit; that is a different response calculation in §6.

For an approximation, matching the leading continuum speed requires

\[
\sigma=r,\qquad h=\frac{r\ell}{c}.
\tag{C9}
\]

This is a **condition on a candidate clock**, not a recovered calibration. If instead \(\sigma\ne r\) is held fixed under refinement, the native principal frequency per comparison time tends to \((r/\sigma)c|k|\). The limiting speed then differs from the intended \(c\). A local residual tending to zero with \(\ell\) is insufficient by itself to establish the intended finite-time correspondence.

## 4. Controlled approximation, including the zero-frequency limit

Assume \(0<r\le1\), (C9), and \(|\theta|\le\Theta<\pi\). Let

\[
\omega_r(\theta)=2\arcsin(r\sin(|\theta|/2)),\qquad
\varepsilon_r(\theta)=r|\theta|-\omega_r(\theta).
\]

The following are nonasymptotic inequalities:

\[
0\le\Delta_{r,r}(\theta)
\le\frac{r^2(1-r^2)}{12}|\theta|^4,
\tag{C10}
\]

\[
0\le\varepsilon_r(\theta)
\le\frac{r(1-r^2)}{24\cos^2(\Theta/2)}|\theta|^3.
\tag{C11}
\]

For (C10), write \((\sin x/x)^2=2\int_0^1(1-t)\cos(2xt)dt\) and use
\(0\le\cos(rv)-\cos v\le(1-r^2)v^2/2\) for \(0\le v\le\Theta<\pi\). For (C11), put \(F(x)=rx-\arcsin(r\sin x)\). Direct differentiation gives

\[
F'(x)=
\frac{r(1-r^2)\sin^2x}
{\sqrt{1-r^2\sin^2x}\,[\sqrt{1-r^2\sin^2x}+\cos x]}.
\]

The denominator is at least \(2\cos^2(\Theta/2)\) on \(0\le x\le\Theta/2\). Integrating and using \(\sin x\le x\) proves (C11). Its leading coefficient is \(r(1-r^2)|\theta|^3/24\), as independently checked by series expansion.

**Finite-time theorem.** Let \(y_0,v_0\in L^2(\mathbb R)\) have Fourier support \(|k|\le K\), with \(\ell K\le\pi/2\). Let \(y\) solve the independently specified (C4). Initialize the unforced native recurrence by the two actual target samples

\[
q_0=J_\ell^*y(0),\qquad q_{-1}=J_\ell^*y(-h),
\qquad h=r\ell/c.
\tag{C12}
\]

For every integer \(N\ge0\) with \(Nh\le T\),

\[
\|J_\ell q_N-y(Nh)\|_{L^2}
\le
\frac{T(1-r^2)\ell^2}{12\cos^2(\ell K/2)}
\left(cK^3\|y_0\|_{L^2}+K^2\|v_0\|_{L^2}\right).
\tag{C13}
\]

There is no lower-frequency cutoff in this estimate. It is a finite-horizon amplitude statement, not an all-depth coercive energy-ball assertion on a band touching zero.

**Proof.** At a Fourier frequency let \(\Omega=c|k|\), \(\tau=h\Omega=r|\theta|\), and \(\omega=\omega_r(\theta)\). The native solution determined by (C12) is

\[
\widehat{J_\ell q_n}=
\left[\cos(n\omega)+
\frac{\cos\omega-\cos\tau}{\sin\omega}\sin(n\omega)\right]\widehat y_0
+\frac{\sin\tau}{\Omega\sin\omega}\sin(n\omega)\widehat v_0.
\tag{C14}
\]

The target is \(\cos(n\tau)\widehat y_0+\sin(n\tau)\widehat v_0/\Omega\). Use the Lipschitz bounds for sine/cosine and \(|\sin(n\omega)|\le n|\sin\omega|\). The two coefficient errors are bounded respectively by \(2n\varepsilon_r\) and \(2n\varepsilon_r/\Omega\). Both have continuous zero-frequency limits; no division by a spectral gap is needed. Substituting (C11), \(n\le T/h\), and (C9), then applying Plancherel and the triangle inequality, gives (C13).

The theorem includes the exact \(r=1\) case. For other fixed \(r\), it yields a controlled \(O(\ell^2)\) approximation at fixed physical comparison band \(K\) and horizon \(T\). It does not select \(\ell\), \(w\), \(h\), \(c\), or the source's actual initial state.

## 5. Forces, the actual scalar readout, and zero modes

### Strict-band energy and the evaluated on-site constant

For an all-depth coercive estimate, restrict to the invariant symmetric band
\(E=\{\theta:\theta_0\le|\theta|\le\Theta\}\), where \(0<\theta_0<\Theta<\pi\), and retain \(0<r\le1\). The bounded multiplier \(A_r\) has uniform strict spectral margins there. Scrutiny 02's proof extends to this infinite-dimensional band by Plancherel: all operators used in the proof are bounded and the same positive margins hold. [R02]

Let \(e(X)^2=\|q-p\|_\ell^2+\operatorname{Re}\langle q,A_rp\rangle_\ell\) for \(X=(q,p)\), and

\[
D_r(\theta)=a_r(\theta)[1-a_r(\theta)/4]
=4r^2\sin^2(\theta/2)[1-r^2\sin^2(\theta/2)].
\]

For the preserved on-site observation \(Cq=q_0\), the optimal state-to-readout constant is now explicitly evaluated:

\[
\kappa_0^2
=\frac1{2\pi\ell}\int_E\frac{d\theta}{D_r(\theta)}
=\frac{F_r(\Theta)-F_r(\theta_0)}{\pi\ell},
\tag{C15}
\]

where, for \(0<r<1\),

\[
F_r(\theta)=
-\frac{\cot(\theta/2)}{2r^2}
+\frac{\arctan(\sqrt{1-r^2}\tan(\theta/2))}{2\sqrt{1-r^2}},
\quad F_1(\theta)=-\cot\theta.
\tag{C16}
\]

Cauchy–Schwarz against the multiplier \(D_r\) proves the bound, with equality attained by a Fourier amplitude proportional to \(D_r^{-1}\), and paired value \(p=(I-A_r/2)q\). The strict cutoffs make these functions admissible. Consequently a prescribed drive supported in the same band obeys

\[
|q_{N,0}|\le\kappa_0
\left(e(X_0)+\sum_{j=0}^{N-1}\|f_j\|_\ell\right).
\tag{C17}
\]

The homogeneous energy ball is invariant. A finite total drive budget gives an enlarged all-depth ball. Bounded forcing without a total-budget condition does not give this conclusion. A one-node impulse has constant Fourier transform and is not confined to \(E\); projecting it changes the spatial forcing profile. These conditions cannot be omitted when applying (C17).

### Continuous forcing requires its own sampling dictionary

For a supplied band-limited continuum force \(F(t)\), the target sample drive is

\[
g_n=\int_0^h
\frac{\sin((h-s)\sqrt B)}{\sqrt B}
[F(nh+s)+F(nh-s)]\,ds.
\tag{C18}
\]

The quotient at zero is \(h-s\). This inherited exact formula is generally different from \(h^2F(nh)\). It requires the force on the relevant neighboring time intervals. At exact compatibility, choosing \(f_n=J_\ell^*g_n\) matches forced samples. Otherwise, with matched initial slices and \(r_n=y(nh)-J_\ell q_n\),

\[
r_{n+1}-2r_n+r_{n-1}+a_t r_n
=g_n-J_\ell f_n-\Delta_{r,\sigma}J_\ell q_n.
\tag{C19}
\]

Here the last product is understood in the common Fourier representation. Since the target impulse multiplier \(\sin(m\sigma\theta)/\sin(\sigma\theta)\) has magnitude at most \(m\), there is the gapless finite-depth estimate

\[
\|r_N\|\le\sum_{j=0}^{N-1}(N-j)
\left(\|g_j-J_\ell f_j\|+
\|\Delta_{r,\sigma}J_\ell q_j\|\right),
\tag{C20}
\]

for \(r_{-1}=r_0=0\) on the principal target band. It controls declared drive mismatch and compatibility error, not an unspecified stress-energy coupling. The stricter energy/readout estimate (C17) remains available when its gap and drive-support conditions hold.

### Zero-frequency scope

The infinite chain on \(\ell^2\) has no nonzero constant eigenvector, although zero lies in its continuous spectrum and low frequencies are not uniformly coercive. This functional distinction does not add a native mass term. The finite-horizon theorem handles the zero-frequency limit directly.

A spatially uniform offset can instead be retained as a separately declared affine background. If its two initial values agree and its uniform force is zero, it stays constant; its on-site value must be added separately to (C17). A general formal uniform component satisfies
\(z_n=z_0+n(z_0-z_{-1})+\sum_{j=0}^{n-1}(n-j)g_j\).
Such a component is outside the infinite-chain \(\ell^2\) perturbation norm. A finite-volume constant mode, if used in another construction, likewise requires its offset to be retained separately. [N1, R02]

## 6. Uniform error of the preserved boundary response

The source already proves, for its Euclidean/spacelike parameter \(p>0\),

\[
G_\ell(p)=\frac1{p\sqrt{4+\ell^2p^2}},\qquad
G_0(p)=\frac1{2p}.
\tag{C21}
\]

Here \(p\) is the positive tangential spectral parameter of the boundary calculation; it is distinct from the real normal wave number \(k\) in §§2–5. It is not an inserted graviton mass. The full source coefficient is \(8\pi G_NG_\ell\), compared with \(4\pi G_N/p\). B4–B6 already contain the integral, continuum limit and first relative correction. [P1]

The new uniform statement is, for \(0<p\le P\),

\[
0\le1-\frac{G_\ell(p)}{G_0(p)}
\le1-\frac1{\sqrt{1+\ell^2P^2/4}}
\le\frac{\ell^2P^2}{8},
\tag{C22}
\]

and

\[
0\le\frac{G_\ell(p)}{G_0(p)}-
\left(1-\frac{\ell^2p^2}{8}\right)
\le\frac{3\ell^4p^4}{128}.
\tag{C23}
\]

These follow from monotonicity and Taylor's theorem for \((1+x)^{-1/2}\), whose second derivative lies between zero and \(3/4\) for \(x\ge0\). The same relative multiplier estimate applies to boundary outputs: for a source whose continuum response lies in \(L^2\), the output difference is at most the middle bound in (C22) times the continuum-output norm. Also \(|G_\ell-G_0|\le\ell^2P/16\). If a bounded individual resolvent is required, impose \(p\ge p_0>0\); both individual responses diverge as \(p\to0\), even though their difference has the stated bounded extension. No estimate here is extended across Lorentzian poles or a separately chosen causal continuation.

The physical normal-momentum normalization in B4 matters for forcing. The ordinary matrix diagonal of \((p^2I+L_\ell)^{-1}\) is \(\ell G_\ell(p)\). Therefore B4's \(G_\ell\) is the on-site response to the discrete approximation \(\delta_{j0}/\ell\) of a unit continuum normal delta source. A unit node basis vector has a different input normalization. This bookkeeping does not fix the physical matter coupling or tensor numerator.

## 7. Independent diagnostics and the remaining input

`normal_chain_checks.py` contains twelve passing checks of the new residual coefficients, phase/residual inequalities, point-readout integral, finite-time convergence and uniform boundary bounds. It does not rerun the full old audit or claim that a test count measures physical confidence.

For a real band-limited \(L^2\) packet with \(|k|\le1\), comparison horizon \(T=8\), \(c=1\), and illustrative \(r=0.7\), the native recurrence was propagated directly from the independently specified target's two initial samples:

| Updates \(N\) | \(\sigma=r\): target error | \(\sigma=0.8\): target error |
|---:|---:|---:|
| 64 | 0.00166308 | 0.44762849 |
| 128 | 0.00041245 | 0.44441096 |
| 256 | 0.00010271 | 0.44291235 |
| 512 | 0.00002563 | 0.44219038 |

The matched-clock errors decrease by approximately four per refinement and remain below (C13). The mismatched-clock errors approach the independently calculated nonzero limit \(0.44148654\), associated with speed \((0.7/0.8)c\). The \(r=\sigma=1\) packet agrees with exact target samples to floating-point accuracy. These tests use the preserved infinite-chain shape and supplied Fourier data; they are not a newly designated physical graph.

For the boundary comparison with illustrative \(\ell=1/8\), \(P=2\), the exact uniform relative error is about \(0.00772212\), bounded by \(0.0078125\). This evaluates a declared low-band approximation, not an observed deviation from gravity.

**Remaining physical attachment.** To turn this into an intended native gravitational instance, the source realization must select its actual graph/weight coefficient and admitted gravitational sector, native initial state and source coupling, physical length/clock calibration, classical tensor readout with its domain and norm, and the independent readable generator with boundary/gauge conventions. The present evidence supplies an exact parameter test and controlled scalar limits before those choices. It does not supply a microscopic tensor constructor, verify metric nondegeneracy, release coupled variables, or establish nonlinear GR equivalence. No such missing input is silently replaced with this review's interpolation or illustrative numbers.

## Source key

- **N1:** operative `GR_QMO_CURRENT_r04a.md`, RP28 §2, native Laplacian/update, exact sine law and qualified zero-mode annotation; manuscript §39.3 for the finite-domain and clock qualifications.
- **N2:** operative installation supplement, protected architecture and active-versus-archival modules.
- **P1:** preserved `MKUltra_ER_TimeShell_Integration_v0_1/REPORT.md`, §2 N1–N5 and §6 B1–B6.
- **P2:** its `MODEL_DECISIONS.md`, source-derived mathematics, new candidate choices and deliberately-not-installed inputs.
- **M2:** manuscript Chapter 63, especially §63.2, the explicitly external-established readable vacuum-wave comparison framework.
- **R02:** Scrutiny 02 `FINITE_DYNAMICS_AND_TARGET_COMPATIBILITY.md`; general energy/readout and independently specified target theorems, used as prior review results rather than replacement source authority.

Exact paths, locator windows and SHA-256 hashes are supplied in `source_locators.json`. `realization_record.json` separates definitions, comparison hypotheses, diagnostic choices and unselected physical inputs.
