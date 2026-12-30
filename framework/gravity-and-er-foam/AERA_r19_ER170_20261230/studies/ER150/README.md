# aera · ER150

Read aera_ER150_The_R07_Mirror_and_R34_Relations.pdf first. ER150_decision.md supplies the expanded proofs, limitations and the follow-up question for ER151. This is a standalone supplement to ER149. Frozen r19 and the repository remain unchanged.

## Reproduce the checks

Unpack the archive and run the following command from the ER150 folder with a standard Python 3 installation. The build used Python 3.12.16. No third-party packages or network access are required. Leave assertions enabled.

    python -I -B -X utf8 verify.py

Compare the output to results.txt. On systems with sha256sum, check file integrity by running

    sha256sum --check SHA256SUMS.txt

A second mode checks all cited files in a materialized copy of xApologies/MK-ULTRA at commit 075e32a6f5307dc493aa98c09cd217384c6545f4. Pass the root of the source tree to verify.py as the only argument. Only the cited paths are required. That mode emits one additional success line. Both modes were tested.

## Calculations

- verify.py checks the citation index and original files, tests key R01, R08, R34, R37, R47, ordered-lift and R61 fields, then runs the four calculation scripts.
- mirror150.py uses the inherited contact127.py builder and original registration verifiers to reconstruct the two quotients. It enumerates chart extensions, checks address mixing and slot placement, and tests the directed interpretation of the four registration pairs.
- relations150.py checks vertex descent on all pairs of partitions of four roles. It tests ordinary and reversible token maps, coupled eligibility for two presentations and a formal relabeling that preserves ordered updates and two fixed references.
- byte150.py compares all 36 ordered six-basin pairs, their ordered two-snapshot records and 144 directed one-coordinate changes under four actions. Its two coordinates are argument slots. The model requires no metric on the six labels.
- closure150.py compares graph closure families, idempotent state operations, marked-site change supports and ordered History words. Its finite carriers are diagnostic examples.

These scripts exercise mathematical implications and counterexamples. The replay never declares a boundary, actual lift, primitive mark identification or physical law at P1. Distinct references held fixed in a test are conditions of that test. The 576 two-step relabelings and 576 single-step incidence tests count different objects.

## Evidence

ER150_sources.tsv maps 97 page references to 34 pinned source files. The qmo and records folders contain 21 complete originals. The R07 and R10 verifiers are Python source stored as text, executed locally by the checks. bundled.json lists the repository paths. ER150_passages.txt contains 1,115 indexed lines from the remaining 13 files. github_blobs.json records the Git blob identifiers. Offline replay checks coverage and the full bundled source hashes. The second mode verifies every cited excerpt against the corresponding full body as well.

The original companion ZIP retains the external input receipt. The local manifest covers this published copy.

