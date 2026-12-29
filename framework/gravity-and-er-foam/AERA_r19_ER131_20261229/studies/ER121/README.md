# aera · ER121 · Reproduction guide

Begin with aera_ER121_Mote_Assembly_and_ER_Incidence.pdf. The main result is on page 3, the graph-only recognition test on page 5 and the conditional response diagnostic on page 11. ER121_decision.md gives the limits and the proposed ER122 question. These materials are separate from the frozen r19 edition.

## Offline replay

Extract the archive and enter ER121. Use Python 3.10 or newer with assertions enabled. The calculations require the standard library only. Verify the manifest before running the supplied reference code.

```sh
sha256sum -c SHA256SUMS.txt
python -B -X utf8 verify.py
```

Compare stdout with results.txt. The driver checks R01, the complementary lift, the assembly protocol and the original R07 and R10 program bytes against ER121_sources.tsv. It executes the two reference verifiers stored as text.

| File | Test |
| --- | --- |
| recognition121.py | Exact tagged matching, two covers, lift order, graph symmetries, and the symbolic residual test |
| gate121.py | Upper labels, mirror, minimum comparison classes and 16 independent port renamings |
| topology121.py | Walks, bypass multiplicity, mod-two ranks, all contact orders and edge-versus-face controls |
| equitable121.py | Exact operator descent and the eight-class comparison |
| reduction121.py | Polynomial identities for free interiors and stationary cross terms |

The source table contains 73 page references pinned to xApologies/MK-ULTRA revision 97b4b6cc9476ea427347312d66c4a4512e3d8772. Each source digest covers the entire file. The external-input digests in inputs.sha256 refer to the originating workspace and are unnecessary for replay. The internal manifest covers this archive's files except itself.

The comparison models test what follows from their declared hypotheses. They supply no physical vertex assignment, transition probabilities, conductances, ER activation or gravitational measurement.
