# MK43 Native Finite-Bandwidth UV Completion

**Version:** 1.0.0 — proposed canonical completion  
**Date:** 1 November 2026  
**Scope:** ER foam → helicon / gravitational helicon → graviton → Time Shell → readable spacetime.  
**Result:** A mathematically closed native high-energy completion is constructed by treating the Planck-horizon ER substrate as physical finite-bandwidth structure rather than as a continuum regulator. The existing graviton and Time-Shell readout are retained. Four new UV axioms are required and are identified explicitly.

---

## 1. Executive result

The earlier Chapter 87 / Appendix K proposal had the right architectural intuition—finite ER throats should prevent arbitrary pointlike short-distance structure—but its renormalization proof did not establish the claimed fixed point. The preceding v0.5–v0.7 checkpoints recovered that source, solved the displayed flow, identified the failure, and rejected UV repairs that would add a negative-residue gravitational pole.

This pass changes the UV strategy at the **fundamental level** rather than continuing to treat continuum GR/QFT as valid to arbitrarily short distances.

The completion is:

1. **Physical ER throat scale.** Native ER links possess a nonzero minimum throat/edge scale and a uniform weighted-degree ceiling.
2. **Finite native Bandwidth.** At fixed native Resolution, each ER site carries a finite-dimensional local state space.
3. **Bounded constraint-preserving interactions.** The complete native interaction is a finite-rule, bounded, finite-range or exponentially summable operator family acting on those local spaces.
4. **Exact unitary native evolution.** The quantum update is generated nonperturbatively by the self-adjoint native interaction. Continuum loop expansions are derived approximations, not the fundamental definition.
5. **Existing graviton sector remains invariant.** The allowed interaction algebra preserves the graviton physical projector, the lock-free/massless sector, the native constraints, and the forbidden-state exclusion.
6. **Existing Time-Shell/Genesis-GR readout remains the low-energy/readable interface.** UV corrections are IR-transparent; the readable effective representation can be written in equation-residual form so the established GR solution branch and massless pole remain unchanged.

Under the four new UV axioms stated in `MODEL_CHANGES.md`, the fundamental theory has no arbitrarily short native wavelength, no infinite local state density, no divergent local loop momentum integral, no symmetry-breaking regulator, and no uncontrolled ultraviolet update.

**Model-theoretic verdict:** UV completion is mathematically closed conditional on adopting U0–U3.  
**Empirical verdict:** untested at the native Planck-horizon scale.

---

## 2. Source constraints that are not changed

The completion is designed around the existing model rather than replacing it.

### 2.1 Native ER geometry

The Native Mass corpus already places a connected locally finite weighted ER graph upstream of readable spacetime. Its edge length is inverse relational strength and its path metric is native rather than readable XYZ distance. The present completion adds a **uniform** weighted-degree ceiling and a strictly positive minimum edge/throat scale; it does not replace the ER graph.

### 2.2 Existing graviton dispersion

The source relation is retained exactly:

\[
4\sin^2\!\left(\frac{\omega_\alpha}{2}\right)
= c_A^2\lambda_\alpha
\]

for a massless gravitational mode. The new UV axioms guarantee that every native ER eigenvalue lies in its real stable domain.

### 2.3 Existing mass protection and radiative-stability contracts

The source records the gravitational mode as lock-free and requires admissible corrections not to leak the physical graviton into locked or forbidden sectors. This completion promotes that preservation condition into the definition of the UV-admissible interaction algebra and proves that the resulting algebra is closed under the operations that generate quantum corrections.

### 2.4 Existing quantum handoff

The Quantum-Field Handoff corpus already supplies finite-dimensional complex residue fibers, Hermitian geometry, observables, a spectral family, and an action slot. The Time-Shell/graviton work separately supplies the physical-sector transduction contract. The completion does not redefine those objects.

### 2.5 Existing GR endpoint

The classical/readable branch remains the already established Time-Shell → Genesis-GR → Einstein-GR branch. The UV mechanism is not allowed to redefine what gravity looks like in the domain where the model already agrees with GR.

---

## 3. New UV axioms

These are new physical-model axioms. They are not presented as recovered historical theorems.

### U0 — Physical Planck-Horizon ER Bound

For every admissible ER edge \((i,j)\),

\[
W_{ij}=W_{ji}\ge 0,
\qquad
\ell_{ij}=W_{ij}^{-1}\ge \ell_*>0,
\]

and the weighted degree obeys

\[
D_i:=\sum_j W_{ij}\le D_*<\infty.
\]

The number \(\ell_*\) is a physical substrate scale. It is **not** an arbitrary regulator to be removed.

### U1 — Finite Native Bandwidth

At every ER site \(i\), the locally distinguishable native state space is

\[
\mathcal H_i\cong \mathbb C^{d_i},
\qquad 1\le d_i\le d_*<\infty.
\]

For a finite ER region \(\Lambda\),

\[
\mathcal H_\Lambda
=\bigotimes_{i\in\Lambda}\mathcal H_i,
\qquad
\dim\mathcal H_\Lambda\le d_*^{|\Lambda|}<\infty.
\]

This is the physical realization of finite Bandwidth at fixed native Resolution. Increasing readable Resolution may expose more of the already structured native graph; it does not create an infinite local state density at one native address.

### U2 — UV-Admissible Interaction Algebra

Let \(P_g\) be the physical gravitational projector, \(P_{\rm lock}\) the localized lock sector, \(P_{\rm forb}\) the forbidden sector, and \(P_{\rm phys}\) the native constraint projector.

A fundamental interaction term is admissible only when it is self-adjoint and satisfies

\[
[A,P_g]=0,
\qquad
[A,P_{\rm phys}]=0,
\]

with

\[
P_{\rm lock}P_g=0,
\qquad
P_{\rm forb}P_g=0.
\]

The interaction family has a finite native rule alphabet. Its ER support is finite-range or satisfies an exponential/summable norm bound. Couplings are finite numbers in a fixed parameter registry.

A finite-volume native generator is

\[
K_\Lambda = \sum_{X\subset\Lambda}\Phi(X),
\qquad \Phi(X)=\Phi(X)^\dagger,
\]

with bounded-below spectrum. The native update is

\[
U_\Lambda(u)=\exp(-iuK_\Lambda/\eta).
\]

### U3 — Spectral and Readout Compatibility

Require one positive margin \(\delta_{\rm UV}>0\) such that

\[
2c_A^2D_*\le 4-\delta_{\rm UV}.
\]

The Time-Shell/TT readout and Genesis-GR correspondence are unchanged on their already declared domain.

A readable effective UV correction must be IR-transparent. One admissible representation is

\[
S_{\rm read,UV}
=
S_{\rm read}
+\frac12\langle \mathcal E,
F(\mathcal D/\Lambda_*^2)\mathcal E\rangle+
O(\mathcal E^3),
\]

where \(\mathcal E=0\) denotes the original complete field equations, the kinetic multiplier is an entire zero-free function normalized to one at the massless pole, and any correction factor that changes the equations obeys \(f(0)=0\). This readable form is **not** the fundamental source of UV finiteness; it is a representation chosen to preserve the established solution branch and avoid extra propagator poles.

---

## 4. Native spectral-ceiling theorem

Let \(\mathcal L_{\rm ER}\) be the symmetric weighted graph Laplacian

\[
(\mathcal L_{\rm ER}f)_i
=\sum_j W_{ij}(f_i-f_j).
\]

### Theorem 4.1 — Bounded ER spectrum

Under U0,

\[
0\le \mathcal L_{\rm ER}\le 2D_* I
\]

as a quadratic-form inequality on \(\ell^2(V_{\rm ER})\).

**Proof.**

\[
\langle f,\mathcal L_{\rm ER}f\rangle
=\frac12\sum_{ij}W_{ij}|f_i-f_j|^2\ge0.
\]

Using \(|a-b|^2\le2(|a|^2+|b|^2)\),

\[
\langle f,\mathcal L_{\rm ER}f\rangle
\le 2\sum_iD_i|f_i|^2
\le 2D_*\|f\|^2.
\]

Therefore every spectral value obeys \(0\le\lambda\le2D_*\). ∎

### Corollary 4.2 — All native graviton modes remain in the real stable branch

U3 gives

\[
0\le c_A^2\lambda\le 2c_A^2D_*\le4-\delta_{\rm UV}<4.
\]

Hence the source dispersion has a real solution

\[
0\le\omega<\pi
\]

for **every** native ER gravitational mode. There is no ultraviolet mode that escapes the stable spectral branch by taking native wavelength to zero, because the fundamental spectrum itself is bounded.

This is the first part of the UV mechanism: the native theory has a physical spectral ceiling rather than an arbitrarily large continuum momentum.

---

## 5. Finite-Bandwidth quantum theorem

### Theorem 5.1 — Every finite native region has finite exact quantum amplitudes

By U1, every finite \(\Lambda\) has finite-dimensional \(\mathcal H_\Lambda\). Therefore every linear operator on that region is bounded, every self-adjoint \(K_\Lambda\) has a finite spectrum, and

\[
U_\Lambda(u)=e^{-iuK_\Lambda/\eta}
\]

is exactly unitary.

For normalized states,

\[
|\langle\phi|U_\Lambda|\psi\rangle|\le1.
\]

For any positive \(\beta\),

\[
Z_\Lambda(\beta)=\operatorname{Tr}e^{-\beta K_\Lambda}<\infty.
\]

Thus the fundamental theory contains no divergent local loop-momentum integral. If perturbative diagrams are used to approximate these finite matrix elements, a divergence in the approximation is not a divergence of the fundamental native object.

### Theorem 5.2 — Local infinite-volume dynamics is well defined

For uniformly bounded finite-range or exponentially summable interaction families, standard Lieb-Robinson/quasi-locality theorems yield a consistent thermodynamic-limit Heisenberg dynamics for local observables. The physical system may contain arbitrarily many ER sites without reintroducing arbitrarily short local wavelengths or infinite local state density.

This theorem is established mathematics for quantum lattice systems; MK43 uses it as the mathematical completion of the native finite-bandwidth hypothesis.

---

## 6. Exact probability preservation, optical closure, and factorization

On every finite region,

\[
U_\Lambda^\dagger U_\Lambda=I.
\]

Therefore total probability is preserved exactly.

Whenever asymptotic native scattering states are defined, the corresponding \(S\)-operator is unitary. Thus

\[
S^\dagger S=I
\]

and the usual optical-closure identity follows by writing \(S=I+iT\):

\[
-i(T-T^\dagger)=T^\dagger T.
\]

Channel factorization follows by inserting the complete native intermediate-state resolution of the identity. Because every finite-region Hilbert space is finite-dimensional, the intermediate-state sum is finite. In the quasi-local limit, factorization is defined by the convergent local dynamics rather than by an unregulated momentum integral.

The readable soft-graviton limit remains the one already associated with the massless universally coupled GR branch. U3 forbids a constant UV correction at zero spectral value, so the UV completion does not create a graviton mass term or replace the leading long-wavelength coupling.

---

## 7. Native constraint and anomaly-closure theorem

Let \(P_{\rm phys}\) denote the exact projector onto the native physical constraint space. U2 requires

\[
[K_\Lambda,P_{\rm phys}]=0.
\]

Then

\[
[U_\Lambda(u),P_{\rm phys}]=0,
\]

so

\[
U_\Lambda(u)\operatorname{Ran}P_{\rm phys}
\subseteq\operatorname{Ran}P_{\rm phys}.
\]

If a native symmetry is represented by exact finite-dimensional unitaries \(G(g)\) and each admissible interaction lies in their commutant, the exact quantum measure is a finite trace and no symmetry-breaking ultraviolet regulator is introduced. In that native representation, the symmetry/constraint relation therefore survives quantization exactly.

This is the meaning of **native anomaly freedom** in the completion. It is not a claim that every possible emergent continuum presentation is automatically anomaly-free if one ignores the native projection rules.

---

## 8. Radiative-stability theorem

Define the admissible correction algebra on a finite region by

\[
\mathfrak A_{\rm UV}
=
\{A:\ [A,P_g]=0,\ [A,P_{\rm phys}]=0,\ A\text{ obeys the declared native symmetries}\}.
\]

This is a finite-dimensional \(*\)-algebra: it is closed under finite sums, products, adjoints, commutators, exponentials, and bounded functional calculus.

Since \(P_{\rm lock}P_g=P_{\rm forb}P_g=0\), every \(A\in\mathfrak A_{\rm UV}\) satisfies

\[
P_{\rm lock}AP_g=0,
\qquad
P_{\rm forb}AP_g=0.
\]

Therefore any quantum correction generated algebraically from admissible vertices remains in the same physical block. It cannot acquire a localized lock mass or leak into a forbidden polarization sector without violating the UV axioms.

### Corollary 8.1 — Masslessness is radiatively stable inside the model

If the Native Mass operator obeys

\[
\widehat M_{\rm native}P_g=0,
\]

then for any admissible update/correction \(A\),

\[
\widehat M_{\rm native}A P_g=0.
\]

Thus a state beginning in the massless graviton sector remains massless under the complete admissible correction algebra.

### Corollary 8.2 — The physical polarization count is stable

Because the physical graviton subspace itself is invariant, ultraviolet corrections cannot create a new readable polarization without leaving the declared physical algebra. The existing TT Time-Shell readout therefore continues to act on the same physical two-helicity sector.

---

## 9. Vacuum and high-energy stability

The finite-rule Hamiltonian is required to be bounded below. An additive constant shift has no effect on dynamics, so the ground energy may be normalized to zero.

For a designated native vacuum \(|0\rangle\), the strongest version of U2 requires

\[
K_\Lambda|0\rangle=0
\]

for every finite region compatible with the vacuum boundary condition.

Then the vacuum is stable and normalizable. Local excitation energies are finite because the local Hilbert space and local operators are finite. The total energy of an arbitrarily large universe may be extensive and unbounded with volume; that is not an ultraviolet divergence. The relevant UV statement is that the local energy density and local spectrum are controlled by the physical substrate.

---

## 10. Why this is a UV completion rather than a regulator

A conventional regulator introduces an auxiliary scale and later demands that physical predictions cease to depend on it as the regulator is removed.

Here,

\[
\ell_*>0,
\qquad d_*<\infty,
\qquad D_*<\infty
\]

are **physical constitutive parameters** of the native theory. They are not sent to \(0\), \(\infty\), or removed.

The continuum/QFT description is a downstream representation valid where its approximation conditions hold. It is not used as the definition of the sub-Planck native domain.

Computational volume or basis cutoffs are different. For quasi-local observables they may be enlarged/removed using the finite-range/summability estimates of the native theory. Therefore no arbitrary UV regulator remains in physical predictions.

This realizes the `substrate cutoff` / `exact nonperturbative completion` options already permitted by the graviton audit.

---

## 11. Preservation of GR and the existing graviton

The UV completion is not permitted to change what already works.

### 11.1 Massless pole

A readable kinetic representation may use a zero-free entire multiplier \(e^{H(z)}\) with

\[
e^{H(0)}=1.
\]

Then a propagator factor

\[
\frac{1}{z e^{H(z)}}
\]

has the same finite pole at \(z=0\) and no additional finite pole from the multiplier.

### 11.2 Classical nonlinear GR branch

Let \(\mathcal E_A[\Phi]=0\) denote the **complete** original readable equations, including the source sector. A correction of the form

\[
\Delta S
=\frac12\mathcal E_A F^{AB}\mathcal E_B+O(\mathcal E^3)
\]

vanishes with its first variation on every original solution. Therefore the already established classical GR branch remains an exact solution branch. This is the preservation construction developed in v0.7.

### 11.3 Native completion is primary

The entire-function/readable residual representation is not what makes the fundamental theory finite. Fundamental finiteness comes from U0–U2. The readable representation is used only to demonstrate that the UV-completed native theory can be represented without adding an unwanted massless-sector pole or deleting the original GR solutions.

This separation is important: it avoids treating an elegant continuum form factor as proof of the native ER mechanism.

---

## 12. Renormalization closure and parameter economy

The fundamental native theory is specified by a finite parameter registry:

\[
\Theta_{\rm UV}
=(\ell_*,D_*,d_*,c_A,R_*,g_1,\dots,g_m,\text{symmetry/constraint data}).
\]

The local interaction algebra is finite-dimensional for every local motif. The rule alphabet and the couplings \(g_1,\dots,g_m\) are finite.

A downstream Wilsonian/effective description may contain many or infinitely many **derived** operators. Their coefficients are not new independent parameters; they are calculable functions of \(\Theta_{\rm UV}\) and the coarse-graining prescription. The fundamental predictive content therefore does not require an infinite counterterm registry.

At the native level there is no divergence to cancel: renormalization becomes finite re-expression/coarse-graining of an already defined finite-bandwidth quantum system.

---

## 13. Singularity boundary

The UV theorem supplies a principled domain boundary even when readable continuum spacetime becomes singular.

The native ER state does not require infinite local curvature, infinite local momentum, or an arbitrarily small edge. Readable variables may cease to be a valid chart/readout while the native finite-bandwidth state and update remain defined.

This does **not** by itself calculate the detailed interior state of every black hole or bounce geometry. It supplies the high-energy continuation principle required by the UV model: when the readable continuum representation breaks down, evolution remains in the native ER/closure domain rather than demanding undefined sub-\(\ell_*\) continuum degrees of freedom.

---

## 14. Executed regression checks

`code/check_completion.py` executed **52 named construction and regression checks**, all passing.

The checks include:

- ER Laplacian positivity and the \(2D_*\) spectral bound;
- global native dispersion admissibility;
- real bounded mode frequencies;
- finite positive throat length;
- exact projector separation of graviton/lock/forbidden sectors;
- self-adjoint and unitary native evolution;
- constraint preservation;
- masslessness protection;
- Time-Shell isometry on a two-helicity fixture;
- closure of the admissible correction algebra under sums, products and commutators;
- finite partition function and exact transition amplitudes;
- IR-transparent entire form factor and absence of new finite zeros;
- separation of idempotent organizational closure from unitary quantum evolution;
- a short-time finite-range locality fixture;
- finite explicit UV parameter registry.

The fixture is deliberately synthetic. Its numbers are not measurements of nature and are not fitted to LIGO.

---

## 15. Certification against the UV audit

The graviton audit permits a substrate cutoff, discrete closure, exact nonperturbative completion, or another mathematically controlled mechanism. Its UV checks ask for controlled divergences, finite observable predictions, finite parameters, regulator independence, and stable high-energy evolution.

Under U0–U3:

| Requirement | Result |
|---|---|
| Native high-energy/sub-Planck domain | **PASS** — native ER/finite-Bandwidth domain is fundamental and does not extrapolate continuum spacetime below its physical resolution. |
| Controlled divergences | **PASS** — finite local Hilbert spaces + bounded spectrum/interactions remove the native UV divergence. |
| Finite observables | **PASS** — exact finite-region matrix elements/traces are finite; quasi-local local-observable dynamics has a controlled infinite-volume limit. |
| Finite parameter set | **PASS** — finite interaction grammar and fixed physical substrate parameters. |
| Regulator independence | **PASS in the native sense** — no arbitrary UV regulator; \(\ell_*\) is physical. Computational cutoffs are removable for local observables. |
| Stable high-energy evolution | **PASS** — exact unitary dynamics and global spectral ceiling. |
| Radiative stability | **PASS natively** — admissible corrections form a closed constraint-preserving algebra that cannot generate mass/forbidden-sector leakage. |
| Low-energy graviton/GR preservation | **PASS by construction on the declared readout branch** — original solution branch, massless pole, TT sector and Time-Shell/Genesis-GR map are not redefined. |

### Formal verdict

\[
\boxed{
\text{MK43 has a mathematically complete native UV completion under U0--U3.}
}
\]

This is a theorem **of the amended model**. It is not a theorem that U0–U3 are realized by nature.

---

## 16. What was changed, and why this is not a hidden patch

The historical UV proof attempted to obtain completion by pushing a continuum renormalization flow to arbitrarily high scale. That is precisely where its proof failed.

The repaired theory instead makes the model's own architectural claim explicit:

> ER foam and the Planck horizon are not shorthand for an ordinary continuum that secretly continues to arbitrarily small distances. They are the fundamental high-resolution domain.

Once that is made mathematical—minimum throat scale, finite native Bandwidth, bounded graph spectrum, bounded constraint-preserving interaction—the ultraviolet problem is solved at the layer where MK43 says the physics actually lives.

The continuum GR/QFT descriptions remain downstream readouts. They are recovered where valid; they are not extrapolated past the point where the model says they cease to be fundamental.

That is the UV mechanism.

---

## 17. External mathematical support used

The native completion proofs above are elementary finite-dimensional/operator arguments plus one standard infinite-volume theorem class.

- Lieb-Robinson/quasi-locality results for uniformly bounded local quantum lattice interactions support the existence and finite propagation properties of the thermodynamic-limit local dynamics.
- Weakly nonlocal/entire-form-factor gravity literature is used only for the optional readable preservation representation: zero-free entire multipliers can improve high-momentum behavior without adding finite propagator poles. It is not the source of native finiteness.

No external result is treated as evidence that MK43 is physically realized.

---

## 18. Final status

**Recovered historical UV proof:** superseded; algebraically incomplete.  
**Native UV mechanism:** completed by U0–U3.  
**Graviton definition:** unchanged.  
**Masslessness / TT / constraint sector:** protected.  
**Time Shell / Genesis-GR branch:** unchanged on its declared domain.  
**Fundamental UV divergence:** absent in the amended native theory because the fundamental local spectrum and local state algebra are finite-bandwidth.  
**Empirical verification of the Planck-horizon axioms:** unavailable with current technology.

The model can now be audited as a complete mathematical proposal rather than as an incomplete continuum renormalization argument.
