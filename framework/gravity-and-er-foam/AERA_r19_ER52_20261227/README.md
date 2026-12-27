# aera · ER research through ER52

**Private research supplement · 27 December 2026 · AERA_r19_ER52_20261227**

[Current question](CHECKPOINT.md) · [ER52 derivation](ER52.md) · [ER34–52 register](ER34-52.md) · [Illustrated ER52](notes/aera_ER52_PrimeObs.pdf)

This folder extends the sibling AERA_r19_ER33_20261227. Keep both. All paths in [INDEX.tsv](INDEX.tsv) and the [page guide](sources/pages.tsv) are relative to the indicated snapshot. The cumulative set contains 56 reports and 372 pages. The older 37 reports occupy 180 pages. The 19 additions occupy 192 pages. Structured records for these additions live in [records.json](records.json). The parent preserves its own original records, examples, controls and selected source data.

| Range | Research question |
|---|---|
| FO01–04 and ER01–16 | Link updates, deformation, attachment, access and inherited orientation |
| ER17–33 | Lineage, occupancy, transfer amount and propagation |
| ER34–39 | Occurrence localization and inheritance at both endpoints |
| ER40–45 | Gravity, metric, signed contacts and route dependence |
| ER46–51 | Inherited continuity, contact identity and witness survival |
| ER52 | Reconstruction before closure and recovery after closure |

The [link inventory](sources/repository_links.tsv) preserves 849 original repository URL occurrences including repeats and older interactive references. The [ER52 table](sources/ER52_sources.tsv) pins its 40 citations to seven chapter files on xApologies/MK-ULTRA at 6acaca5811352b8b0cde277e6c9e309421794ed2. Digests refer to whole chapter bytes. A Git blob identifier covers the Git header and those bytes. The earlier records retain their own pins. A recorded URI does not guarantee current remote availability. The full manuscript and the external edition files are outside these snapshots.

## Run locally

From this folder use Python 3.10 or later without optimization. Keep the interpreter and generated outputs outside the snapshots. Full mode uses NumPy and SciPy in the selected environment.

    python -I -B -X utf8 verify.py --full
    python -I -B -X utf8 checks/aera_ER52_verify.py
    python -I -B -X utf8 checks/aera_ER52_verify.py --case examples/03_late_loss.json

The last command intentionally returns 1. See [the comparison table](ER52.md). Use verify.py without --full for a standard-library replay with the optional numerical extensions omitted. Full mode runs all bundled finite checks, including the ER33 archived tests, the ER34 graph and the ER35–38 archived inputs. The separate ER33 comparison with an external reader PDF is outside this replay. Checksums detect content changes against an expected inventory. They cannot authenticate an untrusted source.

All claims retain the domains printed in the reports. This is a research file set for r20. T0–R7 remain a projected illustration. Historical array checks add no atomic profile to the theory. No change is authorized to the frozen manuscript, QMO, protected material, scientific status or distribution settings.
