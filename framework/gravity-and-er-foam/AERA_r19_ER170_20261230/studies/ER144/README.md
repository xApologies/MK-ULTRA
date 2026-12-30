# aera · ER144

Read aera_ER144_Occurrence_and_common_continuation.pdf and ER144_decision.md. The frozen paper and repository are unchanged. The priority map carries forward the three reviews in ER143. It records affected questions and retained limits. This is a continuation, not a new audit of the entire paper.

## Offline replay

From the unpacked ER144 directory use standard Python 3.11 or later with SQLite support. No network, installation or numerical libraries are needed.

    python -I -B -X utf8 verify.py

Compare with results.txt. Run without optimization because the source verifiers use assertions. SHA256SUMS.txt covers each file except itself. On systems providing sha256sum, run the following from that same directory.

    sha256sum -c SHA256SUMS.txt

## Pinned sources

Repository xApologies/MK-ULTRA at 075e32a6f5307dc493aa98c09cd217384c6545f4. ER144_sources.tsv connects report pages to pinned paths, line ranges, links and SHA-256 hashes. bundled.json maps the full included sources to repository paths. ER144_passages.txt reproduces the cited lines of the other sources. github_blobs.json gives their Git blob references. The offline check verifies references, complete included copies and the line index. For a byte comparison of every excerpt, give verify.py the path to a checkout with the corresponding files materialized as its only argument. This comparison was also run at build time.

Files under data retain the original QMO SQLite database bytes. Their identifiers and table names are in sql_sources.tsv. The original Git and SHA-256 metadata are alongside each file. Queries open SQLite in immutable read-only mode. ER142_first_byte.tsv is the original comparison ledger. The four-label permissions, the eight Boolean guards and the output-label comparisons test implications. They are not P1 observations. The GR-QMO sources in api include the unchanged evaluator and regression test.

The original companion ZIP retains the external input receipt. The local manifest covers this published copy.
