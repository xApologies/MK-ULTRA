# aera · ER185 · Fixed endpoints and departure at u

[Research note](aera_ER185_Fixed_Endpoints_and_Departure_at_u.pdf) · [Editable text](ER185_decision.md) · [Mathematical supplement](ER185_derivations.md) · [Verified output](results.txt)

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER184

## Result

All moves in the Genesis Field table of 360 structural substitutions change one endpoint. This also holds for the 144 cyclic crossings. An independent X update would need an additional admitted action on the relation. Exact endpoint History that must append the update rules out fixation of that endpoint. The effect cannot influence u through unchanged local inputs alone. The full registered P1 application remains unresolved.

Pages 3–5 cover the finite exclusions. Pages 6–9 test the possible action on the relation, admission and the original resident. Pages 10–12 test timing and influence. The supplement supplies the proofs, including the distinction between a changed permission and a departure that becomes possible for the first time.

## Verify

Extract the ZIP, enter the ER185 directory and run Python 3.10 or newer with the standard library and SQLite. Leave assertions enabled.

    python -I -B -X utf8 verify.py

An optional second mode checks the original full payloads at their repository-relative paths. Use materialized source files from [xApologies/MK-ULTRA at 075e32a](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4).

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

Both modes run offline and open the eight SQLite databases read-only. The first mode uses the bundled sources, indexed passages and SQL records. The second additionally checks all excerpted lines, full file digests and database copies against the supplied tree. The archived API is included as text. It is never started. To verify package file digests using GNU coreutils, run the following in the same directory.

    sha256sum --check --quiet SHA256SUMS.txt

| File | Contents |
|---|---|
| verify.py | Pinned references and database checks |
| test185.py | Profile graph, R63 and section examples, prefix checks and local permission tests |
| cradle185.py | Raw R29 examples and cyclic profile checks |
| ER185_sources.tsv and ER185_passages.txt | Page sources and selected r19 and GR QMO lines |
| qmo and records | Complete source documents and test records in the cited revision |
| sql_sources.tsv and data | Database origins, table names and local payloads |
| bundled.json and github_blobs.json | Source paths and object identifiers |
| frozen_r19_pages.tsv | One-based locations in the frozen paper, including inherited context |
| Prior inputs | The local companion archive holds the external input receipt. |
| SHA256SUMS.txt | Digests of the other files in the ER185 directory |

This is the ER185 companion package. It references prior studies, the baseline paper, roadmap and audits by digest. The upstream repository and frozen r19 remain unchanged. No coefficient or P1 generator has been introduced.

