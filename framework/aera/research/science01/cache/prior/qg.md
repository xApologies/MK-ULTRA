# What Chapter 3 actually establishes

**Response to M3 and M4 · private reading of the frozen r19 edition**

Chapter 3, *Quantum Gravity*, runs from PDF pages 361 through 534. The paper describes a quantum representation of gravitational waves under explicit assumptions. The question left open is how to derive a complete, interacting quantum theory of gravity from the underlying aera structures. The two statements have different mathematical content.

This review used the 38,743-passage r19 index, including 1,926 passages in Chapter 3. It searched the manuscript for related constructions, screened the chapter headings and read the decisive passages in context. This is a focused review of those dependencies. It does not certify every inference in the manuscript or exclude a derivation in an unavailable source.

## M3 · A restricted quantum construction is present

The auditor's cited examples are accurate about the particular results they describe. The conclusion would be too broad if read as denying any quantum description of gravity in the paper. The missing comparison is with §3.54.

| r19 location | What the text supplies | What still enters as input |
|---|---|---|
| §1.32, pp. 100–102, (1.151)–(1.159), Fig. 1.16 | Bosonic Fock space, number states, a derivation of their occupation and oscillator energies, a two-polarization expansion and mode mixing. | A one-particle space, frequency choice, canonical normalization, vacuum and commutators. The native step has no assigned laboratory duration here. |
| §§1.180–1.181, p. 162, (1.302)–(1.303) | The field expansion and its intended algebra are stated as a representation target. | A symplectic or canonical derivation for the native physical sector. This explains the auditor's observation. |
| §2.3, pp. 201–203, (2.2)–(2.7), Fig. 2.1 | Varying a specified quadratic discrete action recovers the update. The fixed, unforced graph has a conserved quadratic invariant. | Choice of graph, action and admitted amplitude. A scalar mode of this recurrence cannot select the gravitational helicities by itself. |
| §§3.8–3.14, pp. 365–371, (3.10)–(3.20) | Conditional assembly and membership in the defined field-input class. | Compatible data, including the stationary-action axiom. A bundle fiber and a full field state space have different roles. |
| §§3.34–3.35, pp. 390–392, (3.75)–(3.77) | A sufficient condition for translating evolution between two bounded-generator systems and an error bound if it fails. | Both Hilbert realizations, generators, comparison map, common clock and energy units. An unbounded generator needs its own domain argument. |
| §§3.37–3.40, pp. 394–400, especially (3.94)–(3.99) | States, channels, probabilities, bosonic and fermionic algebra and operator evolution. | A chosen representation and compatible dynamics. |
| **§3.54, pp. 425–427, (3.155)–(3.158), Fig. 3.36** | **Free two-helicity field expansion, canonical commutators, leading coupling to a conserved source, a gauge-variation check and a schematic propagator pole.** | Suitable flat asymptotic background, prior constraint and gauge reduction, vacuum, measure, polarization and kinetic normalization. The pole alone fixes neither the full propagator nor the interacting theory. |
| §3.55, p. 427, (3.159) | Backreaction through the renormalized stress expectation of a quantum matter state on a classical metric. | State, background and renormalization prescription. The metric in this relation remains classical. |
| §§3.74, 3.89–3.91, 3.108, pp. 455, 463–464, 469 | Explicit limits of the field handoff, quantum dynamics and physical identification. | A concrete Time Shell map to the quantum degrees of freedom, an interacting quantization, a renormalization prescription, coupling calibration and high-energy control. |
| §§3.312–3.315, pp. 532–534, (3.435)–(3.437) | Recovery by the adjoint, preservation of trace distance and entropy on the selected isometric image. | The sector identity for the transfer. It implies neither recovery of arbitrarily discarded data nor general unitary quantum dynamics. |

### Check of the interaction in (3.157)

In the convention of §3.54, the metric perturbation is minus the coupling times the chosen quantum field. Insert the pure gauge change into the leading source coupling. Symmetry of the stress tensor makes the two derivative terms equal. Integration by parts gives

$$
\delta S_{\rm int}
= -\kappa_q\int T^{\mu\nu}\partial_\mu\xi_\nu\,d^4x
= \kappa_q\int \xi_\nu\partial_\mu T^{\mu\nu}\,d^4x
- \kappa_q\int_{\partial}\xi_\nu T^{\mu\nu}d\Sigma_\mu .
$$

The variation vanishes for a conserved source and vanishing boundary contribution. The sign in (3.157) is consistent with the chosen field sign. This is a real interaction check. It tests the linear coupling under the adopted gauge transformation. It does not derive that transformation, determine the value of the coupling, or establish consistency at every interaction order.

### Where to look for a stronger result

The classical interaction expansion in §2.51, p. 258, (2.166) supplies powers of a perturbation. Converting those terms to an interacting quantum theory would require a compatible action normalization, constraints, quantization and calculation of amplitudes or other observables. In §2.233, p. 332, (2.375), the running-parameter equation still needs the actual native beta functions. The unitarity and scattering conditions in §§11.92–11.93, p. 1021, (11.102)–(11.103) expressly require a model and asymptotic states. A topology example called UV/IR in §34.957, pp. 2992–2993, supplies no physical scale conversion. The final paragraph of §34.1832, p. 3513, still gives joint shell and quantum dynamics as a research question.

The strongest defensible reading is a conditional field interface plus free gravitational quantization with a leading coupling and restricted transfer results. No complete interacting native theory or controlled high-energy completion was identified in the reviewed evidence. A limited low-energy theory can be scientifically valuable in its own right. A claim confined to a specified energy range would need a stated domain, a controlled approximation, an observable and an error estimate. A claim covering arbitrarily high energy needs a separate argument.

### Suggested language for a separately approved summary or reader note

> What happens if we describe a gravitational wave in quantum terms? In §3.54 we take the two allowed wave patterns on a suitable background and give them a free quantum description. We then check how the field couples to a conserved source. Earlier, §3.14 tells us which mathematical inputs fit together. The step from those inputs to a complete interacting quantum dynamics of gravity is still a separate research question. Section 3.74 lists what that step requires.

This adds signposts for the existing work. It should never be counted as a derivation. The companion note `qg_mode.md` gives a new, conditional free-mode result that could narrow one gap after author review. Its assumptions stay explicit.

## M4 · The original reference is missing, but the current proofs already avoid it

The audit suggests proving the field-level L14 or restating T1 and T2 without it. **The current text takes the second route.** Preserve its historical note. A new claim that the original L14 has been recovered would require authenticated source evidence.

| Source check | What the manuscript says |
|---|---|
| §3.1, p. 361 and §34.351, p. 2534 | The historical field source repeats L13, omits the body of L14 and cites L14 for stationary action. |
| §3.12, p. 367, (3.20) | A14 explicitly postulates the action and stationarity criterion. The measure, boundary conditions and admissible variations belong to the realization. |
| §3.14, pp. 370–371 | T1 invokes A14 directly. T2 checks the tuple against D4. T3 and T4 use an actual admitted output. |
| §§3.89–3.90, p. 463, (3.227) | The paper reiterates the current dependency and the restricted conclusion. |
| §§10.4, 10.6, 16.169, pp. 835, 841, 1410 | The Genesis L14 concerns quotient descent. It cannot fill the historical field-level gap. |

### Compact proof for the reader

**T1, conditional assembly.** Take compatible data satisfying the field-level primitives, definitions, axioms and domain restrictions of §§3.2–3.13. Under these assumptions L1–L4 organize inheritance, the persistent locus and its projection. L5–L8 and A7 supply the complex bundle, projection and section. L9–L10 provide the Hermitian linear structure. L11–L12 supply the operator algebra and spectral projections. L13 supplies the connection and its curvature. A14 supplies the action and the requirement of stationarity for the admitted variations. Together these give each entry of (3.10). The conclusion is conditional assembly. It contains no existence theorem for stationary solutions with arbitrary boundary data.

**T2, interface correspondence.** For the admitted tuple in T1, the base, bundle projection, Hermitian structure, connection, curvature, section, algebra, spectral family and action have their required roles by the same hypotheses. Comparing them entry by entry with D4 in §3.8 gives the claimed structural correspondence. This step uses T1 and D4. No additional stationary-action lemma is needed.

**Residual domain check.** In (3.11), the input of the displayed map must lie in its declared domain. Supplying the entire carrier where an element is expected requires a separate construction. The existing proof explicitly restricts T3–T4 to an actual admissible output. Keep that restriction and its provenance. A bare reference to T4 cannot prove that the full upstream map exists.

### Stable source anchors

- M3 field and coupling — `Quantum/section-3-54~2` through `~13`, especially `Quantum#701`, `Quantum#702`, `Quantum#704`, `Quantum#712`. Backreaction is `Quantum#713`.
- M3 scope — `Quantum/section-3-74~2`, `Quantum/section-3-91~2`, `Quantum/section-3-314~4` through `~7`, `C19/section-34-1832~12`.
- M4 current proof — `Quantum/section-3-8~4` through `~8`, `Quantum/section-3-12~9` through `~11`, `Quantum/section-3-14~3` through `~11` and `~19`, `Quantum/section-3-89~4`.
- M4 historical record — `Quantum/section-3-1~3`, `Transduction/section-10-6~2`, `C19/section-34-351~2` through `~4`.

**Recommended disposition.** Correct the audit's description of quantum scope. Add explicit links from §3.1 to §§3.14, 3.54 and 3.74 and from §1.180 to §3.54. Name the four handoff theorems explicitly at their printed headings and mark A14 as assumed. Keep the full source unchanged until approval. Neither the historical L14 issue nor better navigation accounts for the missing native interacting derivation.
