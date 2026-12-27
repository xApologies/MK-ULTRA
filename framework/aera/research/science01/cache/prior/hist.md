# Did an earlier quantum-gravity proof disappear?

**Finding.** I found no evidence in the historical sources below that the notation change removed a completed interacting quantum theory. The documents already separate the proposed microscopic structure, the represented radiation sector and the assumptions connecting them. They contain useful mathematics. Their own limits explain why a historical completion label and the present audit can coexist. This is a focused source comparison, without a complete revision history or a search of the entire local archive.

## The earlier 11-page exposition

The scientific exposition draft *Spacetime geometry and recoverable information* [A] supplies a particularly useful guide to the intended scope.

| Audit issue | What the draft says | Comparison with r19 |
|---|---|---|
| M1 · origin of the gravitational sector | Page 1, (QG.1)–(QG.2), starts with a supplied feedback map, shell readout and background. The Einstein equation applies on a selected branch with matched matter and boundary data. Pages 6–7, (QG.18)–(QG.19), select the transverse-traceless radiative sector. | Pages 88, 94–95, 144 and 164 likewise distinguish the sector choice and the two helicities it yields. The older argument does not derive the microscopic gauge symmetry. |
| M2 · propagation | Page 2, (QG.5)–(QG.9), derives dispersion and its low-frequency expansion from the supplied recurrence. It qualifies the zero mode. Page 3 requires correspondence between graph and spatial scales and a physical clock. | Section 2.3, pp. 201–203, adds a variational route from a specified quadratic action. The physical calibration still requires independent inputs. |
| M3 · quantum content | Page 3 expressly requires the action, state and matching calculation for a quantitative quantum correction. Pages 6–8, (QG.18)–(QG.24), recover states in a selected isometric image and illustrate loss of information in a subsystem. Pages 8–9 use an illustrative scalar field on a given spacetime. | Sections 3.312–3.315, pp. 532–534, preserve the image-recovery argument. Sections 1.32 and 3.54 supply a more explicit free two-helicity construction and leading source coupling. The image inverse alone cannot select an interacting Hamiltonian or its high-energy limit. |
| M4 · stationary action | I found no field-level L14 proof in the exposition. The relevant historical citations are in [B]. | Page 367, (3.20), declares the premise. Pages 370–371 derive conditional handoff results. |

## The strongest older mathematical evidence

References to **API** below use the actual one-based lines of `evidence/MK43_Ultra_API_CURRENT_CANONICAL.md` in the handoff archive [B]. The line numbers printed in the separate graph report [C] can differ by one.

- **Propagation and protection.** API 53576–53663 gives the recurrence, dispersion and restrictions on the gravitational and localized sectors. Preserving a subspace and excluding transitions to another still allows a shift proportional to the identity within the first subspace. API 54241–54273 includes retention of the massless branch among the conditions for stability. That condition cannot independently prove itself.
- **Feedback and projection.** API 53691–53740 gives the implicit feedback equation and its iteration. The archive's `REPORT.md`, lines 112–120, proves uniqueness of the attachment given the readout and inverse representation maps. Lines 291–297 explicitly flag that evaluating the microscopic operators and determining the projection domain, kernel, gauge quotient and nonlinear extension are distinct issues. This explains why pass labels alone cannot settle M1.
- **Physical states.** API 53860–53913 calls the quantized realization optional. Its norm calculation starts by imposing an isometry on admissible states. An isometry need not be onto. Neither this identity nor the dependency label in [C] §D.37, lines 2506–2536, constructs interacting time evolution. API 54141–54189 specifies the desired constraints, closure and preservation equations. A realization would still need explicit operators and a demonstration of their algebra on a common physical domain.
- **Interaction.** API 54046–54113 proposes path weights, composition and the soft target. Its lines 54109–54112 explicitly leave the native-to-soft derivation and pole residue open. [D] lines 173–181 repeat this limitation in the recovery summary. A route to a test is to specify the weights and intermediate cut, prove each contributing path factors with the correct multiplicity and phase, then compute the soft pole and compare its residue with the target.
- **The missing source lemma.** API 25772–25773 and 25994–25996 invoke L14 for stationary action. These are the two exact L14 references I found in that member. Neither states a proof. Preserve the source record and make T1 and T2 depend expressly on the current axiom. The unrelated Genesis quotient statement at r19 p. 841 cannot fill the gap.

**Disposition.** API 54960–54987 distinguishes recovered material from subsequently generated entries. Retain that distinction. No restoration of a stronger historical conclusion is warranted from these files. A new candidate source would need to show the construction itself, identify its hypotheses and map its objects and operators to the frozen manuscript. The source search examined the exposition's text and selected historical derivations. It did not independently rederive every displayed equation or run archived code.

## Source fingerprints

SHA-256 identifies the exact files inspected. For [B] the digest covers the ZIP.

| Key | File | SHA-256 |
|---|---|---|
| A | `aera_Quantum_Gravity_Geometry_and_Information_02.pdf` | `d311f093ed4f95bfdd056a12f3015fce8614ae2c511d46210f7a41807d0b8b18` |
| B | `MK43_Graviton_TimeShell_Handoff_v0_1.zip` | `4b0986b1b22b794c412219a53542af12fe3f09684d827fa464178ba3110ef232` |
| C | `MK43_Graviton_Readable_Mathematical_Report.md` | `f804ea5151dc009ea2ef851343f9f3f95a8d8a5fdf49fd3fef31e442063880c7` |
| D | `QMO_Universal_Coupling_Graviton.md` | `5f7948c0788b9a331f7e5ee84373783a2718e75ef4301e2075643e947e024b1b` |
