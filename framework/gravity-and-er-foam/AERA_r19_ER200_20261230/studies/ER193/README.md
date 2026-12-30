# aera · ER193 · Ordered transfer at the shared interface

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER192

[Research note](aera_ER193_Ordered_Transfer_at_the_Shared_Interface.pdf) · [Editable text](ER193_decision.md) · [Proofs](ER193_derivations.md) · [Verification results](results.txt)

An admitted relation carries ordered History. A serial composite requires a witnessed interface. The sources do not establish that the available P1 proposal must already contain both legs. A two-boundary comparison can exclude each isolated transfer without identifying the active route. A fixed, positive, unsaturated gradient law on a full square forbids both a single active edge and an exclusive directed route with the other route idle. Its applicability to P1 before selection remains a separate question.

## Reproduction

Extract the ZIP and run in the ER193 folder with Python 3.11 or later, SQLite and assertions enabled. The default test needs no network, third-party packages or earlier archive.

    python -I -B -X utf8 verify.py

With a checkout of the [pinned repository revision](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4) and original line endings, the optional second command compares complete source files and the indexed excerpts as well.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

For an integrity check using GNU coreutils, run the following command.

    sha256sum --check --quiet SHA256SUMS.txt

## Data dictionary

The slots are s, t, b₀, b₁ in that order. For the finite controls m = t and n = b₁. H is the donor and L the opposite receiver, allowing either direction. Flow coordinates a, b, c, d refer to H→m, m→L, H→n, n→L. The fixed row order A, Y, B, X refers to (s,t), (b₀,t), (b₀,b₁), (b₁,s). Comma-separated lists in individual cells preserve order. The R16 comparison uses units of 1/7. The separate sign test has no numerical weight choices.

| Table | Use |
|---|---|
| corners.tsv | ER191 comparison table retained by ER192. The 30 rows with balance_holds equal to one supply the starts. |
| relay_traces.tsv | ER192 relay table. Its first steps, directions, named flags and eventual targets are checked against the new census. |
| supports.tsv | 480 net increments from all forward subsets. A one in refreshed marks changed ordered endpoints that require a row update. A zero makes no claim about independent refreshes. cut_Hm and cut_mL are P and Q. drift_m is the net change at t. target tests the exact slot exchange. |
| totals.tsv | Totals for the full grid, named range, matching boundary changes, target, and the two conditional primitive tests. Seed and all-row tests use only named cases. These are feasibility comparisons. |
| indistinguishable_routes.tsv | The two pure routes for each start have the same ordered pair outputs and incidence coverage. Transaction and path information are excluded from that observation. |
| cut_families.tsv | Forward integer cut solutions grouped by target amount and common drift, prior to slot bounds. |
| gradient_signs.tsv | All 16 subsets of positive edges and attainable flow signs over 75 weak orders of potentials. An only column names the exact set of nonzero edges, all in the stated forward directions. No stationarity or capacity is inferred from signs. |

The four dist columns in supports.tsv give the minimum cyclic crossing counts per ordered pair. A dash marks an out-of-range value for the six-level comparison. The one-crossing restriction is a hypothesis under test. No actual Bandwidth rule is assigned.

## Evidence and limits

- ER193_sources.tsv and ER193_passages.txt connect the report to numbered source lines. The qmo and records directories preserve selected originals. bundled.json and github_blobs.json give source paths and Git identifiers.
- Ten QMO databases are indexed in sql_sources.tsv. verify.py, graph186.py and tile_records186.py check the selected records. test193.py regenerates the ER193 tables and checks exact algebraic identities. The evidence tests have a narrower scope than validation of the theory.
- The frozen_r19_pages.tsv guide includes inherited locators. audit_map.tsv tracks the limited roadmap claims. The external receipt in the original local check ZIP records external baseline and predecessor digests. The attached ER192 copy and previous report have identical extracted page text. The package integrity manifest is SHA256SUMS.txt.
- This individual study leaves the frozen manuscript, the original reports, the repository and _organize unchanged.
