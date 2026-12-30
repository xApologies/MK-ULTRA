# aera · ER192 · Connector return and paired transfers

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER191

[Research note](aera_ER192_Connector_Return_and_Paired_Transfers.pdf) · [Editable text](ER192_decision.md) · [Derivations](ER192_derivations.md) · [Recorded checks](results.txt)

A protected occupant can in principle carry a changing presentation. Each required stage still needs its actual identity witness. The P1 generator rule and the active identity projections have not been established for the proposed exclusive joint event. The finite computations test implications and counterexamples under the specified conditions. They assign no new Bandwidth rule.

## Replay

Extract this folder and run with Python 3.11 or later, SQLite and assertions enabled. No network or extra packages are needed.

    python -I -B -X utf8 verify.py

To check all cited lines and source files against the [pinned GitHub revision](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4), supply a materialized checkout with original line endings.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

For an integrity check from this folder with GNU coreutils, run the following command.

    sha256sum --check --quiet SHA256SUMS.txt

## Tables

Values are integer grid units of 1/7. The slot order is s, t, b₀, b₁. The four rows are A, Y, B, X. The marked address u is separate. No finite control chooses the physical meaning of these values.

| File | Interpretation |
|---|---|
| corners.tsv | ER191 comparison table. Only the 30 rows with balance_holds equal to 1 supply starting exchanges. |
| ER190_relay_paths.tsv | The predecessor’s 100 relays within 1 through 6. S and C identify which of s and b₀ changes first. |
| relay_traces.tsv | All 120 routes on 0 through 7. The named column selects the 100. First is in for H to m and out for m to L. A view groups identical starting slots and exact midpoint sequences. The incident columns flag changes in ordered slot pairs at each step. |
| capacity.tsv | All feasible endpoint transfers through one connector, including larger amounts. The example sequence gives one capacity witness per case. No priority is implied. |
| return_orders.tsv | The 25,088 initial directed unit transfers with zero-based slot indices. Number the unused edges 1, 2, 3 along the alternate path from receiver to donor. A word such as 213 executes the second, first and third in order. Each word restores every slot while leaving the entire original boundary idle. |

## Evidence

- ER192_sources.tsv maps report pages to pinned GitHub lines. ER192_passages.txt contains excerpts. The qmo and records folders preserve selected source files, including both sides of the R22 discrepancy.
- The data folder contains ten read-only source snapshots indexed by sql_sources.tsv. Their first column refers to a relevant report page. The individual assertions are in verify.py, graph186.py and tile_records186.py. The numerical comparisons are in test192.py.
- bundled.json, github_blobs.json and SHA256SUMS.txt identify original paths, Git objects and package digests. The external receipt in the original local check ZIP is the external baseline and predecessor record. The earlier papers and audits are outside this individual study.
- frozen_r19_pages.tsv carries forward the edition guide. audit_map.tsv tracks the limited roadmap scope. No edit to frozen r19, the repository or _organize is included.
