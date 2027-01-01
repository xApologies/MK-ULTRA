# aera • Before the bridge fires

Research checkpoint, 1 January 2027. Read [the illustrated note](aera_ER_Firing.pdf) first. The [claim register](decisions.csv) separates results by assumption. P1 stays on hold. The frozen r19 baseline, the ER200 conditional metric reconstruction and the remote repository are unchanged.

## Findings

1. **The growing perturbation makes a compulsory prediction.** In a sufficiently narrow region of growth near the established six-site D2 resonance, at each small nonzero step an opposite strong current pair differs and at least one nominally weak contact carries modal current. This is a local result on part of the resonance curve. If a common nonzero conversion equates these currents to the corresponding native net transfers, paired strong transfers or silence on both weak links exclude that mechanism. Six consecutive paired strong-current comparisons force exact local half-turn symmetry even outside the narrow growth region. Native admission needs a verified map from the physical occurrence, including its History, to those quantities. See [re-resolution](admission/admission.md), [current tests](mode/mode.md) and [the inherited instability proof](prior/resonance.md).
2. **A fixed angle at firing leaves a measurable question about the past.** On one [synchronized 72-mark walk](marks/marks.md), one silent mark switches places with a positive transfer. The two successive blocks agree at every round boundary and have identical positive donor order. A single earlier reading differs. The last endpoint of the edge to move identifies the difference. The [fixed-frame replay](retention/retention.md) retains enough History to recover it, yet its transported mismatch stays fixed and its next conditional row agrees.
3. **There is a deadline for the physical change.** With the same full-gap affinity and phase identification, the growing solutions cannot use the opening angle unchanged for even the first donor in every round. Any four consecutive small rounds on the specified growing cone contain one where both candidate donors would require a change. See [first donor](donors/first.md). The [direction construction](geometry/lift.md) proves local geometric freedom with four active constraints and different transports at different sites. Its paths are existence examples. Native selection and later use by the activation rule remain open.

No coefficient has been fitted or added. The 1/12 transfer is the observed gap of 3 units out of 36 on the comparison. The cosine −1/2 is read from the relative phase. The historical coupling remains symbolic. The prior section x = 49/50 and isolated algebraic y test simultaneous mathematical attainability in parameter space. They do not select a physical law. The six-site current observations and event marks use separate clocks. Identifying them is conditional. This work establishes neither a general stability result nor quantum gravity closure.

## Next native discrimination

At a read of the same directed edge and surviving occurrence, record the last prior endpoint including silent marks. Check whether the retained ancestral path at R3–R7 exposes that endpoint before the first positive transfer. Evaluate the actual transported relative direction, normalized directional masses, both opposite net amounts and both weak contacts. Keep the original activation inputs and decision order. If the path is available but the angle and next row are invariant, the proposed route stops there. A differing row must still survive selection and alter a measured strength. Neither retargeting the frame test nor introducing a new dependence on the last endpoint counts as a physical derivation.

## Reproduce

Tested with Python 3.12.16, SymPy 1.14.0 and NumPy 2.3.5. From an extracted copy run the first command offline. The other two use a local checkout matching the pinned files. Keep assertions enabled.

~~~sh
python -I -B verify.py
python -I -B audit_sources.py /path/to/MK-ULTRA
python -I -B retention/check_retention.py /path/to/MK-ULTRA
~~~

The first command verifies the [file digests](SHA256SUMS.txt), runs all six programs, and checks the saved [source replay receipt](retention/source_run.txt). The third executes the pinned QMO controls. The [offline transcript](verification.txt) omits the package digest line because it was generated before packaging. Passing the checks verifies the stated algebra and finite enumerations with the supplied assumptions. The analytical arguments are in the linked notes.

## Provenance

[Source ledger](sources.csv) records nine file identities, line ranges and URLs for [MK-ULTRA revision b64366b63976](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14). The source audit is scoped to the identified rules and implementations. Input CSVs are unchanged from these checkpoints.

| Included file | Source archive | Archive SHA-256 |
|---|---|---|
| [all_steps.csv](input/all_steps.csv) | aera_ER_Activation_History.zip | dcc5229a346ea72be03171ebfcd9bfa79c31340ae5278c70efdabb496330b9c6 |
| [joint_history.csv](input/joint_history.csv) | aera_ER_Three_Cases.zip | 843d30d74ed722fb056ab51c5237008449045fdb6f630183e13a0c5ce469c8f7 |

