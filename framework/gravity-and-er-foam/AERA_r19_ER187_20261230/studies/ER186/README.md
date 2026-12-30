# aera · ER186 · Tile inheritance and the first read at u

[Research note](aera_ER186_Tile_Inheritance_and_the_First_Read_at_u.pdf) · [Editable text](ER186_decision.md) · [Proofs](ER186_derivations.md) · [Recorded checks](results.txt)

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER185

## Finding

The R61 endpoint records jointly fix the current ordered basin pair on the assumed mixed boundary. The complete maps from a witnessed X update to either tile remain unspecified. If one tile appends the event exactly, or both tiles jointly determine whether the same source-specific portal is available next, a single archived nonloop step cannot keep both records fixed. The report gives the separate test for classes of continuations. In a matched cycle with fixed environment and identical prior inputs to the Bandwidth update, History is the only immediate candidate among the three new controls. Authorized local access and an effect on the marked departure remain unproved.

Pages 2–4 cover inheritance and independence. Pages 5–8 derive the graph, reconstruction and continuation results. Pages 9–12 compare the update laws and specify the remaining P1 test.

## Replay

Extract the archive. From the ER186 directory, run Python 3.10 or newer with its standard library and SQLite. Leave assertions enabled.

    python -I -B -X utf8 verify.py

The first mode runs offline. It checks the bundled whole sources, index coverage, all nine read-only databases and the finite arguments. To compare the actual excerpt text and original payload hashes as well, supply a materialized checkout of [xApologies/MK-ULTRA at 075e32a](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4) with the repository-relative paths in the source tables.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

To check the package digests with GNU coreutils, run the following in the same directory.

    sha256sum --check --quiet SHA256SUMS.txt

| File or folder | Purpose |
|---|---|
| verify.py | Revision, source, database and replay checks |
| tile_records186.py | R61, R62 and structural closure records |
| test186.py | Profile graph, sequence decoding, filter changes, prefix families and observation tests |
| partitions186.py | All 203 equality patterns on six states |
| class186.py | All 4,140 equivalences on eight portal names |
| ER186_sources.tsv and ER186_passages.txt | Page references, original file digests and selected lines from r19 and the GR QMO |
| qmo and records | Complete cited source files and archived data examples |
| sql_sources.tsv and data | Database locations, hashes and local copies |
| bundled.json and github_blobs.json | Repository paths and source identifiers |
| frozen_r19_pages.tsv | One-based locations in the frozen PDF, including prior context |
| Prior inputs | The local companion archive holds the external input receipt. |
| SHA256SUMS.txt | Digests of the other files in this directory |

The two ER185 PDF entries in the input list have different byte digests. Their twelve pages have matching extracted text. The checks address finite mathematical statements and source scope. They do not determine the physical P1 realization, assign a coefficient or modify frozen r19. This package contains ER186 and its supporting checks. The full paper, prior studies, roadmap and audits are identified by digest.

