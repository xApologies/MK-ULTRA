# aera · ER research through ER33

**Private research snapshot · 27 December 2026 · AERA_r19_ER33_20261227**

[Current checkpoint](CHECKPOINT.md) · [ER33 derivation](ER33.md) · [Illustrated ER33](notes/aera_ER33_Independent_Sites.pdf) · [Report index](INDEX.tsv) · [Page guide](sources/pages.tsv)

The 3,516-page private aera r19 remains frozen. These notes record source findings, mathematical consequences, explicit hypotheses, counterexamples and open questions for r20. Their numbers have local scope. They authorize no change to the paper, protected expressions, source questions or QMO. Review for disclosure before sharing any research file.

## Find a result

| Records | Subject |
| --- | --- |
| FO01–FO04 | Candidate link dynamics, historical lift, Bandwidth and deformation |
| ER01–ER05 | Persistence, identity, support and local organization |
| ER06–ER10 | Initial chirality, facing surfaces and Resolution |
| ER11–ER16 | Direct access, R1, inherited addresses, orientation and short loops |
| ER17–ER23 | Cycle parity, shell order, overlapping ancestry, T4 and depth |
| ER24–ER30 | Gravity propagation, successors, adjacency, response, T6 and redistribution |
| ER31–ER33 | Minimum generator count, a transfer on both beads and site recovery |

The [first register](FO01-ER16.md) retains the earlier argument and the [second register](ER17-33.md) summarizes the subsequent 17 notes. [records.json](records.json) includes the original 20 structured records with their optional detailed fields and 17 new records. All entries share an ID, title, finding, document path, page count, note page range, SHA-256 and scope. The 37 PDFs contain 180 pages. The four standalone HTML examples reproduce earlier controls. The [link inventory](sources/repository_links.tsv) records 257 URL occurrences, including repeats and HTML links. A reference records provenance. Availability at the remote destination is a separate matter.

## Reproduce locally

Use Python 3.10 or newer without optimization. Run the following from the snapshot root.

~~~text
python -B -X utf8 verify.py
python -B -X utf8 verify.py --full
~~~

The first command uses only the standard library. It checks the inventory, checksums, sequence, index and selected inputs and runs 17 check programs and two example inputs. Full mode uses NumPy and SciPy for 20 programs and two examples. Full mode includes the numerical portion of ER29 and the checks for ER19, ER21 and ER22. Some numerical comparisons depend on the local array libraries. Preserve any diagnostic if results differ. A separate optional comparison of the exact frozen reader's Figure 6.8 needs PyMuPDF.

~~~text
python -B -X utf8 verify.py --full --reader "ABSOLUTE_PATH_TO_aera_r19_Private_Review.pdf"
~~~

The optional comparison checks one diagram in a hash-matched PDF. It does not verify all inferences in r19. The verifier checks the listed artifacts and finite conclusions only. It never executes the archived H2 runner. Keep results outside this directory. Its local Git attributes preserve exact bytes when a separately authorized update is made.

## What is preserved

- The [lineage record](sources/lineage.json) identifies the previous complete handoff by digest. Its 20 notes, interactive examples and check files are preserved. ER17 was recovered separately and ER18–32 came from their working outputs. The 13 existing companion programs for ER19 and ER21–32 are carried forward. ER33 adds its own program and two JSON examples. One new supplement replays specific tests from ER17, ER18 and ER20. It is separate from the original reports.
- [baselines.json](sources/baselines.json) and [the original Science 01 member map](sources/ER16_original_science01_members.tsv) describe the earlier snapshot. Its Science 01 paths are relative to the archive inside the original handoff retained offline in the outer bundle. The private Science 01 evidence is deliberately excluded from this installation. The complete reader, chat transcript and original project archives remain external.
- [H2.json](sources/H2.json) identifies the original numerical archive and maps the 13 selected members to their exact stored bytes. Two existing arrays are reused. Historical runner text is stored as inert source evidence. The verifier packs just the indexed inputs into a temporary ZIP for the old readers. Its outer hash differs from the original by design. The separately retained original data are authoritative for any broader reconstruction.
- The research notes include private working labels and source references. Review the scope of any later repository upload separately. The installation includes no push operation.

No new editions, new fixed parameters, source adjudications or empirical claims are implied.
