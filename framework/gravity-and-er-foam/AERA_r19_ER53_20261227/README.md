# aera · Research through ER53

[Checkpoint](CHECKPOINT.md) · [Derivation](ER53.md) · [Illustrated research note](notes/aera_ER53_ChirShift.pdf) · [Cumulative index](INDEX.tsv) · [Page guide](sources/pages.tsv)

The 57 reports on 383 pages comprise FO01–04 and ER01–53. This folder adds one report and its exact arithmetic checks to the two preserved sibling snapshots. Use each index row’s snapshot folder and document path relative to the parent. The historical registers remain in [ER33](../AERA_r19_ER33_20261227/README.md) and [ER52](../AERA_r19_ER52_20261227/README.md). References retain their original pins. The [link inventory](sources/repository_links.tsv) includes 872 PDF and seven interactive references, with repeats. The [ER53 table](sources/ER53_sources.tsv) records all 30 source links across five chapters.

## Reproduce the checks

Use Python 3.10 or newer with assertions enabled. Full mode uses NumPy and SciPy. The optional external Figure 6.8 comparison needs PyMuPDF and a materialized r19 PDF. Run from this directory.

    python -I -B -X utf8 verify.py --full --reader ../../aera/reader/aera_r19_Private_Review.pdf
    python -I -B -X utf8 checks/aera_ER53_verify.py --network examples/network.json
    python -I -B -X utf8 checks/aera_ER53_verify.py --loop examples/loop.json

Omit the reader argument for a replay without the separate reader comparison. Omitting --full skips earlier numerical extensions. The cumulative run includes all earlier positive and negative controls. The two new examples report +1/5 from B2 to A2 and −1/5 from B0 to A0 in the same formal case. The numbers have no physical calibration.

These documents record research for a future edition. The scientific text and evidence of r19 are unchanged. No claim of physical confirmation or complete quantum gravity follows from this replay.
