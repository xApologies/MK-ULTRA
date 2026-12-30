# aera · ER173 · R3 memory and R4 ancestry

[Report](aera_ER173_R3_Memory_and_R4_Ancestry.pdf) · [Editable text](ER173_decision.md) · [Check results](results.txt)

**Result.** R4 must preserve the incoming ancestry register. With a resolvable full History, successive parent appends recover every recorded B visit. The R3 fields and R4 reference calls do not establish which P1 transaction the register contains. The persistent boundary incidence and authorized History read at u remain open.

## How to read the study

- Pages 2–4 distinguish the two Genesis roles, the R3 source reference, the R4 register contract and the reference code.
- Pages 5–7 prove recovery through witnessed appends, the exact predecessor test for fixed dependencies and the condition for a cycle count to equal a visit count.
- Pages 8–9 trace the implemented R3 write and R4 read. They compare archived cases with and without the pair input and two different views of the same 17 environment states.
- Pages 10–12 separate persistent boundary incidence, permitted access, the decision about a visit and the decision about allowed departures. The final page states the proposed ER174 question.

## Run the verification

Extract the archive and run the following from its ER173 directory. Use Python 3.11 or later with the standard library and SQLite support, with assertions enabled.

    python -I -B -X utf8 verify.py

The optional second mode also checks the materialized repository files at revision 075e32a6f5307dc493aa98c09cd217384c6545f4. Supply a checkout containing the original source payloads.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

Both modes passed from a clean extraction at packaging. All 45 source payloads matched the pinned publication manifest. The source run adds one status line.

## Verification scope

- verify.py validates the URL index, included originals, coverage of the numbered passages, R01 and three immutable database payloads. The second mode also compares every original or excerpt against its complete materialized source file.
- test173.py checks the contact and pipeline interfaces, all six shared Phase 3 register definitions and 35 field entries, the archived stage lists, and 15 corresponding assignments across the two R implementations. It checks the R3 means, R4 candidates, R6 survival and R7 flags with exact arithmetic on the stored decimal values of the two three-cycle records.
- runtime173.py parses the reference pseudocode and E050 source. The source programs in qmo are stored as text. No reconstructed simulator is run and no numerical parameter is chosen for P1.
- control173.py compares the E044 classes and the E046 normalized distances on the E043 orbit. It recomputes pairwise comparisons from the printed data. It does not rerun the original simulations or assume that their retrospective readout is available at u.
- The proof controls cover 1,093 ordered histories with three role labels, all 4,096 directed dependency graphs on four fixed nodes without self-edges and all 15 nonempty choices of role nodes in each graph. Each graph test enumerates all closed sets and independently computes predecessor reachability. Cycles are included. The examples test the general reasoning and are not sampled Genesis paths.
- The additional controls compare 3,279 sequences of cycle counts, 1,728 cases of visit and permission recovery, a fixed projection and a distinction first revealed by departure. A failed universal prefix test is a counterexample in that declared record family only.

## Evidence index

- ER173_sources.tsv maps 105 PDF links to pinned paths and line ranges. ER173_passages.txt contains numbered extracts from 12 larger files. bundled.json maps 30 full originals to their repository paths. github_blobs.json records the object hashes. A repository account may be needed to open the links.
- sql_sources.tsv identifies the Closure, R62 and R47 databases. frozen_r19_pages.tsv gives physical reader pages. audit_map.tsv carries the earlier audit scope and updates the relevant findings.
- The input receipt in the local companion ZIP lists the separately held reader, roadmap, audit papers and prior decisions. SHA256SUMS.txt covers every archive member except the checksum manifest itself.

This package is limited to ER173. The research note and checks leave frozen r19 and the repository unchanged.
