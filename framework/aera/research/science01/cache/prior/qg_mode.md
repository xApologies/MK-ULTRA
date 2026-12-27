# A quantum realization of one stable graph mode

**New conditional result for author review · outside frozen r19 · M2 and M3**

There is a precise question we can answer using the discrete action already on p. 201. Can a quantum oscillator follow the graph update exactly at every step, without treating the step as an infinitesimal time interval? On the strict oscillatory band, the answer is yes once a canonical quantum representation is chosen. This result neither selects the gravitational mode nor constructs its interactions.

## Inputs and new choices

Use the finite fixed real symmetric graph of §2.3, zero external drive, a real unit eigenvector of ERLap with eigenvalue $\lambda$, and the coefficient $\eta=\mathrm{GraphSpeed}^2\lambda$ of p. 202. Restrict this calculation to $0<\eta<4$. Choose dimensionless coordinates and a unit of action for this example. Its commutator scale is one. This is an explicit normalization choice and supplies no conversion to laboratory units. Keep the native step as an integer.

Write $\mathrm{ModePos}_n$ for the real component of $\mathrm{GravMode}[n]$ along that eigenvector. This discussion uses new local labels in roman type. They do not amend r19 or its registry. A prime below denotes the next step. The one-step summand of (2.5), restricted to the mode, is

$$
\frac12(\mathrm{ModePos}'-\mathrm{ModePos})^2
-\frac{\eta}{2}\mathrm{ModePos}^2.
$$

The negative partial derivative in the first slot and the positive derivative in the second define the incoming and outgoing discrete momenta, denoted by $\mathrm{ModeMom}$ and $\mathrm{ModeMom}'$. The fixed-endpoint variation identifies the outgoing momentum of one step with the incoming momentum of the next. Thus

$$
\mathrm{ModeMom}'=\mathrm{ModeMom}-\eta\,\mathrm{ModePos},
\qquad
\mathrm{ModePos}'=\mathrm{ModePos}+\mathrm{ModeMom}'.
$$

Elimination of the momenta gives (1.48) on this eigenvector. This is a variational realization of the recurrence, conditional on (2.5).

## The exact canonical map

Define the centered momentum $\mathrm{MidMom}=\mathrm{ModeMom}-(\eta/2)\mathrm{ModePos}$. This shear preserves the canonical two-form since the extra term is proportional to the exterior product of the position differential with itself. Use the principal $\mathrm{StepPhase}_\lambda$ in (1.52). Put $\mathrm{ModeSin}=\sin(\mathrm{StepPhase}_\lambda)>0$. Then $\cos(\mathrm{StepPhase}_\lambda)=1-\eta/2$ and $\mathrm{ModeSin}^2=\eta(1-\eta/4)$. Substitution yields

$$
\begin{pmatrix}\mathrm{ModePos}'\\ \mathrm{MidMom}'\end{pmatrix}
=
\begin{pmatrix}
\cos(\mathrm{StepPhase}_\lambda)&1\\
-\mathrm{ModeSin}^2&\cos(\mathrm{StepPhase}_\lambda)
\end{pmatrix}
\begin{pmatrix}\mathrm{ModePos}\\ \mathrm{MidMom}\end{pmatrix}.
$$

The determinant is one. The map preserves the canonical form in this two-dimensional phase space. Substitution in the single-mode contribution to (2.7) gives

$$
\tfrac12(\mathrm{ModePos}'-\mathrm{ModePos})^2+
\tfrac{\eta}{2}\mathrm{ModePos}\,\mathrm{ModePos}'
=\tfrac12\left(\mathrm{MidMom}^2+\mathrm{ModeSin}^2\mathrm{ModePos}^2\right).
$$

The mixed term cancels by $\cos(\mathrm{StepPhase}_\lambda)-1=-\eta/2$.

## A quantum representation, explicitly chosen

Use the single-mode bosonic representation of §1.32 with number basis $|m\rangle$ for nonnegative integers $m$. On its finite linear span let $a$ lower $|m\rangle$ with coefficient $\sqrt m$, with $a|0\rangle=0$. Let $a^\dagger$ raise it with coefficient $\sqrt{m+1}$ and use $N=a^\dagger a$. The commutator on that span is $[a,a^\dagger]=I$. The span is a common invariant dense domain for all polynomial identities below. The underlying Hilbert space is the full square-summable sequence space.

Choose the operators

$$
\widehat{\mathrm{ModePos}}=\frac{a+a^\dagger}{\sqrt{2\,\mathrm{ModeSin}}},
\qquad
\widehat{\mathrm{MidMom}}=-i\sqrt{\frac{\mathrm{ModeSin}}{2}}(a-a^\dagger),
\qquad
\widehat{\mathrm{ModeMom}}=\widehat{\mathrm{MidMom}}+\tfrac\eta2\widehat{\mathrm{ModePos}} .
$$

Their position and momentum commutator is $iI$ for either momentum convention. Define the unitary one-step operator $\mathrm{ModeStep}$ by

$$
\mathrm{ModeStep}|m\rangle=
e^{-i\,\mathrm{StepPhase}_\lambda(m+1/2)}|m\rangle.
$$

Every coefficient has modulus one and conjugating each phase gives its inverse. Direct evaluation on the basis shows $\mathrm{ModeStep}^\dagger a\,\mathrm{ModeStep}=e^{-i\,\mathrm{StepPhase}_\lambda}a$. The creation operator transforms with the conjugate phase. Substituting into the displayed position and centered momentum recovers exactly the two rows of the classical matrix. In particular the position operator, evolved by integer powers of this unitary, satisfies the zero-drive recurrence as an operator identity on the stated domain.

For (2.7) **choose** the symmetric product of positions at successive steps in place of their classical product. The cross terms then cancel in the same order on both sides, leaving

$$
\tfrac12\left(\widehat{\mathrm{MidMom}}^2+\mathrm{ModeSin}^2\widehat{\mathrm{ModePos}}^2\right)
=\mathrm{ModeSin}\,(N+I/2).
$$

This operator commutes with the step. Its coefficient is the sine of the phase. The unitary uses the phase itself. Equating their coefficients would generally give the wrong evolution. No absolute physical energy is assigned.

## Limits and check

This constructs a consistent free quantum realization of a selected finite-graph amplitude. A finite collection of mutually orthogonal stable modes can use a finite tensor product of these representations. The graph includes a constant mode with zero eigenvalue. At either endpoint the displayed normalization is singular and (1.53) allows linearly growing solutions. The construction does not cover those modes. The argument also works for a scalar amplitude, so it cannot establish spin, native gauge reduction or graviton identity. Choosing a canonical representation and an ordering rule is an extra hypothesis. No microscopic interaction, measured clock, continuum correspondence, renormalized coupling, high-energy completion or independent empirical prediction follows.

Reproduce the arithmetic using `python -B qg_check.py` and compare with `qg_check.json`. On the ring in Figure 2.1, p. 203, the mode with index 3 has angle $2\pi\cdot3/32$. Its eigenvalue is twice one minus the cosine of that angle, plus 0.4 times one minus the cosine of twice that angle. The results are $\lambda\approx0.58398740245$, $\eta\approx0.15791019362$ and $\mathrm{StepPhase}_\lambda\approx0.40004131810$. The script applies the exact ladder rules to finitely supported vectors without truncating the oscillator. It tests both updates, the recurrence, commutator, inverse and symmetrically ordered invariant for 14 vectors at each of four stable values and rejects four endpoint or out-of-band values. Floating-point checks support the derivation. The analytic identities above carry the proof.

**Source pins.** Equations (1.48), (1.51)–(1.53) and (1.151)–(1.157). In the passage index, see `Gravity/section-2-3~5` through `~22`, `Graviton/section-1-32~12` through `~29` and `Quantum/section-3-40~6` through `~9`. The five local labels ModePos, ModeMom, MidMom, ModeSin and ModeStep had no hits in the r19 passage text or first-use registry. They require editorial registration only if this proposal is accepted.
