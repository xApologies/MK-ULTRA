# aera • Reverse audit of frozen r19

30 December 2026 · Research supplement · ER200 baseline

Start with **aera_r19_Reverse_Audit.pdf**. All conclusions refer to the supplied reader and [MK-ULTRA at dd107ad4f5a4](https://github.com/xApologies/MK-ULTRA/commit/dd107ad4f5a41e318a337f4e95d8774765a0def0). This supplement records proposed changes and conditional tests. The frozen reader and its governing decisions remain unchanged.

## What is included

| File | Use |
|---|---|
| derivations.md | Proofs, scope, source controls and the new conditional dispersion result. The calculation separates existence of a reader from evidence for the actual installed reader. |
| r19_revision_plan.md | Six proposed insertions, ready-to-review text, M1–M8, all five steps in audit 3, the wider physical findings and editorial corrections. |
| audit35.csv | All 35 requirements, preserved historical decisions, current registry assessment, review-specific test, PDF sections and pinned links. Scroll horizontally for the links. |
| observation12.csv | Ten comparisons transcribed from the restored assessment. “Where to look” is the archived worksheet or audit reference. No new detector analysis. |
| inputs.tsv | Role, size and original SHA-256 for each of the five sources. The input labels avoid local filenames. |
| sources.tsv | Location index with repository-relative paths, source file SHA-256 values where indexed, canonical line ranges and links. The older canonical line ranges in audit35.csv are maintained in the restored version. |
| checked_blobs.tsv | Direct GitHub blob comparisons for selected primary files, including the supplied checklist, restored canonical text, and key ER and Science01 records. Git object identifiers and content SHA-256 values use different conventions. |
| verify.py and checks.json | Reproducible algebraic and numerical controls with reference outputs. |
| SHA256SUMS.txt | Checksums of the public review files, excluding the checksum list itself. |

## Interpretation of the audit records

A1 is the original three-page assessment. A2 is the four-page expanded edition. A3 is the two-page focused assessment. A3.1 through A3.5 refer to its five proposed steps. M1–6 appear in A1 and A2, M7–8 in A2. These are related sampled reviews. Their observations provided test cases. No claim is made to have re-proved every statement in 3,516 pages or to have performed external peer review.

The RP28 ledger is historical. The 1 November first ruling recorded 31 passes. The amendment recorded 35 under its own criteria. The restored assessment distinguishes 15 passes within their stated scopes, 19 partial findings and one compatibility result at item 12. “PASS as record” indicates a recorded claim, not experimental validation. The restoration itself does not recertify any item. The columns headed registry_scope_status and registry_detail preserve that registry wording. The proposed test in this_review_test is the result of this comparison. No score is recomputed under a new standard.

The signed propagation correction, new link variation, response rank test and ER200 route comparison are conditional deductions for review. The ring and 18-link values come from supplied examples. The choice of harmonics and controls is an analytical test independent of any detector target. There is no new fitted physical constant or claim of a selected, measured or preregistered Genesis branch.

## Reproduction

Use Python 3.10 or newer with SymPy. The run was checked on Python 3.12.16 with SymPy 1.14.0. From an extracted copy run

    python verify.py

The script checks the White control, ring frequency, moment expansions, an alternating two-site cell, the angular bound, the 18-link response and ratio endpoints, two operator phase controls, switching, ER200 incidence, a cone determinant identity, both possible readout-rank outcomes, checklist coverage and package checksums. Purely mathematical controls with small matrices are separate from the inherited physical examples. Exact assertions use symbolic arithmetic. Floating values permit only numerical roundoff. The tests do not certify native physical admission, verify a measurement or rerun the original reports.

For a source check use the SHA-256 values in inputs.tsv against the original supplied files and the repository paths in sources.tsv against unmodified files at the pinned revision. Preserve exact bytes and line endings. The 35-item comparison and the ten detector rows are traceable to [assessment.json](https://github.com/xApologies/MK-ULTRA/blob/dd107ad4f5a41e318a337f4e95d8774765a0def0/api/gr-qmo/registry/gravity_audit/assessment.json). The main PDF includes clickable references on each page.

## Evidence boundary

The supplement is a review of a pinned edition. The [derivations](derivations.md), [revision proposals](r19_revision_plan.md), [checklist](audit35.csv) and [review PDF](aera_r19_Reverse_Audit.pdf) carry no adoption decision. The [source table](sources.tsv) identifies the original repository paths and line ranges. The input hashes identify source bytes and do not attest to the availability of private review documents. No private workbook is required by the analytical controls.

See [the current authority](../../CURRENT.json) for the manuscript and registry versions. The tests use a self-contained copy of the mathematical examples. They do not access detectors or remote services.
