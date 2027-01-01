# Does D4 expose an identity for each passing share?

## Source and scope

D4 in Pipeline 2 is the artifact-channel interface. In the GR QMO, Definition D4 at lines 64600–64619 concerns a dependency edge. The two objects have different types. The QMO edge can name a distinct occurrence when the requisite construction exists. The shared number 4 supplies no map between the two objects.

Pipeline 2 v0.4, lines 15–55, describes 11 structural channels, protects their identities, and assigns inherited chirality and recursive memory to D3 and D5. At R0 it checks channel integrity. At R1 it identifies channel gates. R2 uses those gates to regulate transfer and records its History at D5. See lines 171–266. This assigns responsibility. It does not evaluate a separate permission for each of 12, 22 and 32. No new identifiers are inferred from the channel numbers.

## The two layouts cannot be identified by position

The blank v0.1 template manifest, lines 5–36, calls its zero-based channel 10 an ancestry / closure reference. The template expressly contains no populated atomic topology. Its README, lines 10–20 and 40–50, assigns population to the atomic profile translator. The H-v2 manifest, lines 30–72 and 79–100, declares 13 named channels and records the blank 11-channel arrays separately. Compare the actual fields.

| Index | Blank v0.1 slot | H-v2 name | Use in the reconstructed traversal |
|---|---|---|---|
| 0 | T0 chirality substrate | core_persistence_protium | Preparation |
| 1 | T1 chirality occupancy | shell_occupancy_1s | Preparation |
| 2 | T2 adjacency topology | open_shell_vacancy_1s1 | R4 overload |
| 3 | T3 propagation topology | occupancy_load_1e | Preparation and ledger reference |
| 4 | T4 persistence emergence | core_shell_coupling | No named read |
| 5 | T5 proto-material density | chirality_abs_admissibility | Preparation |
| 6 | T6 classical continuity | pair_closure_topology_H2 | Preparation and later R4 candidate |
| 7 | T7A core persistence | mixed_closure_admissibility | No named read |
| 8 | T7B shell occupancy | mixed_anchor_lobe | No named read |
| 9 | T7C closure equilibrium | polarization_shell | No named read |
| 10 | ancestry / closure reference | closure_topology | Preparation, R2 correlation and R4 recovery |
| 11 | No slot | redistribution_resistance | Preparation and R4 |
| 12 | No slot | environment_admissibility | Preparation, R1 surface and R4 |

The last column concerns reads of the H-v2 dictionary by name. The source tensor, sign field and numerical pipeline inputs have their own roles. In particular, slot 10 in the populated example can influence the prepared shell or geometry indirectly. Once that preparation is fixed, its explicit R2 use measures closure correlation after the exchange. Replacing the closure reference with its complement in a two-cell diagnostic reverses that correlation without changing the gross amounts or inventories. This control intervenes on inputs to identify a dependency. It does not authorize such a mutation during a native traversal.

Eight named fields are read from initialization through R2, and nine across the T and R functions. Keeping 11 of 13 original names gives 78 possible coordinate subsets. Ten retain all eight early reads. Six retain all nine reads. In the original-function control these six subsets reproduce the full diagnostic ledger and all returned R snapshots. Every other subset, including the first 11, encounters a missing name. The check deletes named input entries for these diagnostics. It does not claim that the original file loader accepts a truncated input. Preserving an observed calculation is weaker than preserving the whole source. These counts neither choose a canonical subset nor rule out a nonlinear translator, an augmented register, or an independently specified encoding.

## What the numerical exposure actually gates

The ER33 H2 runner identifies itself as a reconstruction at lines 12–28. It reads the H-v2 manifest by name, lines 61–69. Its input specifies the v0.3 Pipeline 2 reference. This is a related implementation, not an execution of every v0.4 requirement. The prepared R1 surface reads H-v2 channel 12, the shells and the persistence boundaries. The R2 field update multiplies each current continuity by a common cell exposure. The two source manifolds are kept separately. No per-share dispatch occurs in this update.

There is a precise limit to interpreting environment admissibility as a mandatory on/off switch. Use two cells with equal persistence boundaries, the same shell vector (0, 1) for both components, and a spatially constant environment field. These are diagnostic arrays. Either 0 or 1 in the environment field is clipped to a positive effective value, respectively the original floor or 1. Write the floor as ε = 10⁻¹². The unnormalized surface values cubed are εE/20 and E/20, with E the clipped value. The factor 1/20 comes from the original boundary expression at zero normalized contrast. The maximum surface value exceeds 10⁻⁵ even in the lower case. The minimum is 10⁻⁴ times the maximum. The difference clears the source cutoff, so both choices yield the same normalized surface (0, 1).

With prepared stocks eight and five in the exposed cell, the original exposure of 3/25 gives net movement 9/25 of one displayed unit in the first exchange. The zero and unit environment controls gave identical gross movements over three cycles. Moving the shell to the other cell shut off the first transfer. This establishes the failure of a zero-valued field to impose a universal veto in the reconstructed R1 formula at fixed preparation. No claim is made that these prepared arrays occur in a native Helicon. The 3/25 coefficient belongs solely to the archived example.

## What reversible chirality lifting preserves

Hydrogen_Corridor_Transfer_Analysis.md, lines 26–73 and 89–146, supplies the two branch amplitudes for each nonnegative source-channel value s and common signed chirality c.

$$
 R=s(1+\max(c,0))/2,\qquad L=s(1+\max(-c,0))/2.
$$

Both branches have the original channel support. Recover s as twice the smaller branch, and c as twice their difference divided by s on supported channels. The source manifold is recoverable in this algebra. At a common cell and common chirality the lift is linear in s. If several contributions are summed, any permutation of their bindings to receiving slots leaves the same total lifted fields. All six assignments of three origins remain indistinguishable to a gate reading just this aggregate. A separate register linking the individual contributions or a retained occurrence index would change the test.

## What even a finer common mask could do

Take a stronger hypothetical rule giving separate binary permission to each channel at a cell. Assume an occurrence has a fixed nonempty support of inherited channels and is routed whole, so every channel it uses has to agree on send or stay. This tests a specific proposed mechanism and places no restriction on arbitrary classifiers of individually available records.

Two overlapping supports must make the same decision, since the shared channel cannot both move and stay. Conversely, if no channel joins occurrences with different decisions, opening the union of moving supports and closing every other channel realizes precisely that split. This proves a necessary and sufficient condition for this mask model. It does not select a mask.

The saved layer record first separates 32 from 12 and 22 at update 3 and separates 22 from 12 at update 8. Each pair is at the same site at its first split. Hence for unchanged channel supports these three occurrences need pairwise disjoint supports if that mechanism alone is to reproduce both separations. For example, if each individually obeyed the H-v2 report's lower bound of six supported channels per cell, at least 18 channels would be required. That lower bound is observed for the H-v2 source manifold. **There is no evidence that it holds for each share.** The unconditional conclusion is narrower. The shared numerical exposure and a lifted sum alone do not supply a decision or a binding for each occurrence. Distinct protected inputs accessible separately would require their own audit.

## Verification

- [Exact controls](check_channels.py) check the two-branch algebra, subset counts, first separations, mask criterion and floor arithmetic. The mask test exhausts every nonempty triple of supports over one to four channels and counts disjoint allocations for 11, 13 and 18 channels.
- [Pinned replay](replay_channels.py) reads five original files at revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14. It checks the two manifests and the Pipeline 2 contract, verifies actual named reads in the runner, and compiles only reviewed functions. The [receipt](receipt.txt) concerns small control inputs with NumPy. It does not rerun the original 32-cubed arrays. The H-v2 lift formula and its reported support bound are taken from the source analysis.
- Numerical source locations in MK43U_H2_concurrent_traversal_reconstructed.py.txt are 75–91, 175–184, 199–364, 370–421 and 429–447. The exposure is in phase3_ready_pipeline.json at line 158. See the opening lines of the replay for pinned file paths.
