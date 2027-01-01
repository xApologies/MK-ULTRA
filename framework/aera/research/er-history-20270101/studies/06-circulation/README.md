# aera • Energy redistribution, ER strength and persistent circulation

31 December 2026 • Research supplement following [the energy-gradient study](#continuity). This archive adds new derivations and verification programs. It leaves P1 on hold, r19 frozen and the ER200 metric reconstruction conditional. It contains no repository rewrite.

Start with [the illustrated research note](aera_Persistent_Circulation.pdf). The six-site ring is a mathematical comparison chosen because its three pairs of opposite sites can support two independent wave patterns. Interpreting the geometric half-turn as the Helicon involution, identifying active weights with historical affinity and identifying stored Energy with continuity each require independent support. No physical constants are fitted. Numbers in the results follow from the recurrence, ring symmetries or explicit inequalities.

## Results and limits

| Question | Finding | Derivation |
|---|---|---|
| Can the original gradient change the contacts? | The incoming-state rule admits a strict window for two successive pairs of flips with their antipodes. | [The six-site calculation](helreview/six.md) |
| Do those contacts set the ER and wave strengths? | Three independently obtainable ratios must agree under the proposed common law. A single wave can miss an edge entirely. | [Independent tests](link/closure.md), [strength recovery](strength/strength.md) |
| Can the wave turn without hidden net wave work? | There is an exact edgewise zero-work class. Its transport and phase follow from the upstream ratio under the common law. The graph sector has its own energy question. | [Wave work](energy/work.md) |
| Can this response persist? | The fixed symmetric tail has a sharp spectral criterion. A small fixed splitting can imitate persistence for any finite observation window. A common changing strength preserves the signed area. | [Persistence and splitting](strength/detuning.md) |
| Can changing bridges sustain a rotating field? | The exploratory local D2 system admits an exact orbit. Its sign-reversing solution carries current opposite to the bridge motion. General standing inputs can acquire orientation. The symmetric zero-work input cannot do this in homogeneous D2 with uniform initial bridges. | [Feedback orbit](dynamics/orbit.md), [reflection test](link/closure.md) |
| Does it resist disturbances? | A full-ring linear stability window exists with the mean drift removed. An explicit neighborhood preserves circulation for any prescribed finite number of nonlinear steps. Indefinite nonlinear stability is open. | [Linearized system](dynamics/stability.md), [nonlinear bounds](dynamics/finite.md) |

## Continuity

The preceding study is named aera_Energy_Gradient_ER.pdf. All identities needed here are restated or derived in this archive. Each note defines its local symbols. For example, the pulse coefficient U applies to the uniform background of the first comparison. In the separate D2 calculation U denotes the coefficient on a strained edge. The D2 x is an amplitude ratio, so the corresponding strength ratio is its square. All energy and current predictions are for the specified discrete wave convention.

The [MK-ULTRA source snapshot](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14) is pinned in [sources.csv](sources.csv). The source ledger includes the supporting r19 chapters, canonical QMO, ER–Time Shell checkpoint and prior Science 01 reference files. The archive carries links and content hashes in place of duplicate source corpora. Canonical QMO lines 63307–63319 classify the local-edge and breathing proposals as exploratory. Lines 65230–65260 distinguish the structural Helicon and its representations. Lines 66199–66239 distinguish historical affinity, conditional movement and ER strength. The earlier prescribed Science 01 wave work test does not supply the joint observations needed here.

## Next admissible evidence

For one ordered History, record the six site identities, boundary, path permissions and support before, during and after a contact change. Retain the angular and chirality inputs, actual threshold outcomes, stored amounts with their measures, signed transfers, ER path lengths or independent response readings, and consecutive wave amplitudes with their unpulsed phase. Use the direct residuals in the six-site and link notes before interpreting a nonzero winding. Check orientation transport, native Unit-String valuation, the admitted continuity circulation and the winding class on that carrier. Until those tests pass, the wave is a conditional candidate for a Helicon.

## Reproduce

Use Python 3 with SymPy available in the interpreter environment. Verification used Python 3.12.16 and SymPy 1.14.0. Extract the archive, change to its root and run

```sh
python3 -I -B verify.py
```

The runner checks the SHA-256 manifest and executes all eight programs in isolation without network access or external data. [verification.txt](verification.txt) records the mathematical checks before packaging. The programs verify the stated algebraic identities and finite enumerations. The arguments about limits, existence, stability and interpretation are supplied in the notes. No program asserts physical validation.
