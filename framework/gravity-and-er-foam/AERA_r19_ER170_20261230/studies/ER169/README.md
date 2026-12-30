# aera · ER169 · B seed contexts and occupant identity

29 December 2026 · Frozen r19 · Roadmap task 1 · Following ER168

The registered B state contains two distinct lower filled positions. R34 can keep their ordered relation within a larger configuration. Separate local records, a joint state and a dependency graph answer different questions. The lift selector needs an actual typed step and a realized source. The examined P1 records do not provide a specific identity reassignment.

The deliverable consists of **aera_ER169_B_Seed_Contexts_and_Occupant_Identity.pdf** and **ER169_decision.md**, an editable version with the diagrams converted to tables. Pages 1–4 derive the registration and incidence result. Pages 5–7 test the source of the operative rule and the information available to a distributed update. Pages 8–11 address the resident, conservation, fixed-null geometry and cyclic phase paths. Page 12 identifies the remaining P1 question.

## Reproduce the checks

After extracting the ZIP, enter the ER169 directory. Run with assertions enabled. The replay uses the Python standard library including sqlite3. It was tested with Python 3.12. No network connection is needed.

```sh
python -I -B -X utf8 verify.py
```

Compare the result with **results.txt**. To check the integrity of the other files on a system with GNU Coreutils, run the following command.

```sh
sha256sum --check SHA256SUMS.txt
```

An optional independent source comparison uses the cited files from the [pinned MK-ULTRA commit](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4). With the original files on disk at their repository paths and original line endings, pass the root directory as an argument.

```sh
python -I -B -X utf8 verify.py /path/to/materialized/repository
```

This compares the full indexed sources, excerpt text and database snapshots with the materialized files. It prints one additional success line. Only the indexed paths are needed. The offline run checks excerpt line coverage, hashes of complete originals, pinned links, database records and the conditional calculations. The archive manifest also covers the excerpt file.

## Evidence

- **ER169_sources.tsv** maps 99 PDF footer links to repository paths, line ranges and SHA-256 hashes of the full originals. **github_blobs.json** records their Git identifiers.
- **qmo/** and **records/** contain 21 complete source files. **bundled.json** maps those names to repository paths. **ER169_passages.txt** preserves the 1,234 indexed lines of 11 longer texts with their original line numbers.
- **sql_sources.tsv** identifies the Closure, R62 and R47 database snapshots in **data/**. The verifier opens the copies read-only. Their status fields distinguish the structural occupancy and shared-Resolution lifts, candidate phase model, path objects and missing concrete action.
The original companion ZIP retains the external input receipt. The local manifest covers this published copy.

## Scope of the calculations

**test169.py** reconstructs the R01 quotient and the directed incidence construction in §34.214. It checks record restriction, the two-site gluing example from §16.276, current occupant recovery and the exact conditional assignment counts. It enumerates all 7! permutations fixing q, checks side adjacency and orientation, and compares breadth-first distances on the R37 graph with all 36 reversed-pair distances.

These controls neither assume a physical movement nor choose between candidate P1 lifts. The assignment counts describe possible bijections under stated restrictions. A symmetry of addresses is a different object from a relocation of identities. R37 describes a discrete phase model. The winding argument in the report is analytic. The tests use no fitted coefficients, synthetic P1 basin values or probabilities.

The audit adds a separate research note. Frozen r19 and the repository are unchanged.
