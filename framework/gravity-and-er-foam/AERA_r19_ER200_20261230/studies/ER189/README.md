# aera · ER189 · Y, B and joint support

[Research note](aera_ER189_Y_B_and_Joint_Support.pdf) · [Editable text](ER189_decision.md) · [Derivations](ER189_derivations.md) · [Verification log](results.txt)

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER188

## Result

An authorized current Y or B row can answer the b₀ label question with the ordered X argument. The registered P1 contact does not establish this access at u. The native definition of joint support supplies a necessary connectedness condition. It leaves the permitted event and its actual support to the instantiated update. The physical disposition remains unresolved under (31.32).

The finite test revisits all 121 compatible ER188 assignments. It enumerates 190 pairs of initial and final assignments for the same X change, and checks 275 serial orders. These are conditional label comparisons. They are not counts of physical histories, relative likelihoods or generator multiplicities.

## Using the tables

* [readout_cases.tsv](readout_cases.tsv) gives the pair remainders, b₀ distinction and shortest earlier contrasting t route with fixed B labels. A dash means outside the 60 eligible starts. “none” means no contrasting t occurs in that fixed component.
* [same_X_outcomes.tsv](same_X_outcomes.tsv) gives all targets, changes of the Y and B remainders, connectivity of the changed labels in the conditional four-edge graph, and all valid orders with one change per affected role. The source and target tuples are always in the order s, t, b₀, b₁. The flags use 1 for yes and 0 for no. The final column separates possible orders with a slash.
* [ER188_labels.tsv](ER188_labels.tsv) is the byte-identical predecessor comparison table. Its digest is checked along with a fresh enumeration. The present comparison lets b₀ and t both vary within their stated ranges.

## Replay

Use Python 3.11 or later with the standard SQLite module and assertions enabled. From the extracted ER189 directory run the following command for an offline replay.

    python -I -B -X utf8 verify.py

To verify all cited file bytes and passages against a materialized [source tree](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4), add the repository path. The cited paths must exist with their original line endings.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

For a file integrity check using GNU coreutils, run the following command in the same directory.

    sha256sum --check --quiet SHA256SUMS.txt

## Source record

| File or folder | Contents |
|---|---|
| test189.py | Independent enumerations, recovery, support and local ordering controls |
| verify.py, graph186.py, tile_records186.py | Read-only source and database tests, including retained ER186 controls |
| ER189_sources.tsv, ER189_passages.txt | Page references, repository paths, line ranges, file digests and numbered excerpts |
| qmo, records | Full cited records, including source code preserved as text |
| data, sql_sources.tsv | Ten source databases and their indexed provenance |
| bundled.json, github_blobs.json | Original locations and Git object identifiers |
| audit_map.tsv, frozen_r19_pages.tsv | Roadmap scope and cumulative frozen-paper page guide |
| Receipt in original local ZIP | External reader, audit and predecessor file receipts |
| SHA256SUMS.txt | Packaged file checksums |

This package contains the individual ER189 study. The frozen reader, audits and prior research packages remain external inputs. No repository or local _organize update was performed.

