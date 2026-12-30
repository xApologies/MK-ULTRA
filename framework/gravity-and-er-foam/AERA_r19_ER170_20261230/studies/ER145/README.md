# aera · ER145

Read aera_ER145_What_survives_the_next_update.pdf and ER145_decision.md. The frozen paper and repository are unchanged. The priority map carries forward the three reviews in ER143. It records affected questions and retained limits. This is a continuation, not a new audit of the entire paper.

## Offline replay

From the unpacked ER145 directory use standard Python 3.11 or later with SQLite support. No network, installation or numerical libraries are needed.

    python -I -B -X utf8 verify.py

Compare with results.txt. Run without optimization because the source verifiers use assertions. SHA256SUMS.txt covers each file except itself. On systems providing sha256sum, run the following from that same directory.

    sha256sum -c SHA256SUMS.txt

## Pinned sources

Repository xApologies/MK-ULTRA at 075e32a6f5307dc493aa98c09cd217384c6545f4. ER145_sources.tsv connects report pages to pinned paths, line ranges, links and SHA-256 hashes. bundled.json maps the full included sources to repository paths. ER145_passages.txt reproduces the cited lines of the other sources. github_blobs.json gives their Git blob references. The offline check verifies references, complete included copies and the line index. For a byte comparison of every excerpt, give verify.py the path to a checkout with the corresponding files materialized as its only argument. This comparison was also run at build time.

The numerical path entries in path_weights.tsv use the exact unmodified QMO regression kernel. covering_masks.tsv tests all 343 positive covering edge subsets inside the three-label block. The integer ranks in square.py encode comparisons only. square.tsv lists every cut of every weak order compatible with the balance identity alone. Each new gap between ordered levels is strictly positive. After the constant term cancels, an equality of linear combinations of gaps is attainable exactly when all coefficients vanish or have both signs. This screen does not certify that a particular ordered stress profile is produced by physical inputs. Scope of the disagreement proof is a fixed time-homogeneous sector with positive coverage.

The original companion ZIP retains the external input receipt. The local manifest covers this published copy.
