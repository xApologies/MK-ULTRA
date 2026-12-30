# aera · ER188 · Genesis generators and marked lifts

[Report](aera_ER188_Genesis_Generators_and_Marked_Lifts.pdf) · [Editable text](ER188_decision.md) · [Derivations](ER188_derivations.md) · [Recorded checks](results.txt)

30 December 2026 · Frozen r19 · Roadmap task 1 · Follows ER187

## Research result

The P1 evidence reviewed here does not establish an instantiated X generator assignment, its authorized use at u or the disposition of the marked departure under (31.32). The status is unresolved. The study finds a positive reconstruction rule for the fixed R63 example and proves that equal X changes can conceal distinct competing patterns on the R61 toy branch. The six-label test, the E023 local catalog and the R63 example are distinct comparisons. No physical identification among them is assumed.

Pages 2–6 test what the parent can supply and what a local reader can recover. Pages 7–9 describe the finite endpoints and competing actions. Pages 10–12 distinguish admission, the actual gate and the evidence needed after re-resolution and closure.

## Replay

From the ER188 folder, run the offline command with Python 3.11 or later, its standard SQLite module and assertions enabled.

    python -I -B -X utf8 verify.py

To compare every cited source payload and excerpt against a materialized [MK-ULTRA source tree](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4), add the checkout path. File bytes must be preserved.

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

A complete local set of cited files at their repository paths is sufficient. The verifier uses read-only data access. It needs no network or package installation. To check the file manifest with GNU coreutils, run the following in this directory.

    sha256sum --check --quiet SHA256SUMS.txt

## Contents

| File or folder | Purpose |
|---|---|
| test188.py | Geometry, E023, R63, mixed labels, support sets and logical controls |
| mixed_labels.tsv | Every compatible start. The target columns give final a,b. A dash means no target of that type or no applicable comparison. The last column tests the separate branch where c can change. |
| E023_word_check.tsv | Every archived state with its counts, stored forward words and separate reverse-letter flags. The reverse flags do not assert a recorded word. |
| graph186.py and tile_records186.py | Genesis graph and database controls retained from ER186 |
| verify.py and results.txt | Offline checks and recorded output |
| ER188_sources.tsv and ER188_passages.txt | Page-level GitHub links, line ranges, whole-file digests and cited text extracts |
| data and sql_sources.tsv | Ten source databases with provenance and links. The short local names are indexed in the table. |
| records and qmo | Archived source files in full. Source code received as evidence is stored as text. |
| bundled.json and github_blobs.json | Paths and original Git identifiers |
| frozen_r19_pages.tsv and audit_map.tsv | Cumulative paper locators and roadmap scope |
| Receipt in original local ZIP | Frozen sources, earlier studies and receipts for the two ER187 PDFs. Their page text agrees. |
| SHA256SUMS.txt | Package integrity checks |

This is the individual ER188 study. The frozen reader, audits and previous studies are external inputs. The existing repository and local _organize folder were left unchanged. The finite checks verify source records and conditional deductions. They do not instantiate the actual P1 update.

