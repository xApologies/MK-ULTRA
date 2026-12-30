# aera · ER171 · R4 and the R47 History read

[Report](aera_ER171_R4_and_the_R47_History_Read.pdf) · [Editable text](ER171_decision.md) · [Recorded checks](results.txt)

R4 can take ancestry History as input. Its registration and interface descriptions leave the actual b₀-first attachment and an authorized read of a specific B transaction at u unresolved. Sections 6 and 7 show how to identify an occurrence where the required evidence is retained. Sections 9 and 10 distinguish a parent read, a joint read and independent local recovery. Section 11 states the preservation conditions.

## Replay

From the extracted ER171 directory, with Python 3.11 or later and the standard library including SQLite, run with assertions enabled.

    python -I -B -X utf8 verify.py

The expected output is in results.txt. For the additional raw source checks, pass the path to a materialized copy of MK-ULTRA at revision 075e32a6f5307dc493aa98c09cd217384c6545f4.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

The source replay compares all 37 linked text and code files and all three database payloads. The offline replay verifies the included originals, source ranges, database assertions and the logical controls. SHA256SUMS.txt covers the package contents apart from that manifest.

## Evidence and scope

- ER171_sources.tsv maps 89 report links to pinned lines. ER171_passages.txt carries numbered excerpts. bundled.json maps complete text, code and record files to their original paths. github_blobs.json records Git blob identities.
- sql_sources.tsv locates the additional Closure, R62 and R47 database files. The verifier opens them as immutable records.
- frozen_r19_pages.tsv lists physical pages of the frozen reader. audit_map.tsv follows the audit register. ER171 addresses the first roadmap priority only.
- The input receipt in the local companion ZIP records the separately held frozen reader, roadmap, three audit inputs and relevant earlier ER decisions.
- The tests compare the UCM and Pipeline 2 signatures and inspect the reference builder call. The builder itself is unspecified in the supplied pseudocode. Its result is never fabricated.
- The E050 test interprets the four indicated source assignments in an exact polynomial ring. It tests symbolic identities, without running a floating-point stress experiment. The source code retains historical numbers. No value is fitted or transferred to P1.
- The R09 provenance script is replayed. The layered-word and view-graph controls use finite labels. The 255 graphs are the nonempty subsets of eight triples of binary readings and answers. Counts are logical cases without probabilities. The synthetic receipt fixture checks an exact ordered record. Other presentations need their own witnessed equivalence.
- The nine T7 to R7 records are from one separate 113-item archive. They are distinct from the E050 calculation. Neither comparison is a physical Genesis realization.

The proposed ER172 investigation is on the final report page. Frozen r19 and the published research tree remain unchanged.
