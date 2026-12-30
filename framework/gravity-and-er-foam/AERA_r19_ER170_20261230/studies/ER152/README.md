# aera · ER152

Start with aera_ER152_Tile_Basins_and_the_LEFT_Scaffold.pdf. ER152_decision.md contains the proofs, assumptions, limits and proposed question for ER153. This is an incremental research package following ER151. It leaves the frozen r19 and the repository unchanged.

**Result.** A separate local field is supported in the occupied-tile model. No active whole LEFT allocation is available. Current ordered occurrence access at P1 and operative lift selection remain unresolved. The charts X and Y test a possible common parent. Their native admission is an open premise.

## Replay

From the extracted ER152 directory use Python 3 with the standard sqlite3 module and assertions enabled. No network access or third-party dependencies are required.

    python -I -B -X utf8 verify.py

The expected output is in results.txt. On systems with sha256sum, the following command checks every other file in this directory.

    sha256sum --check SHA256SUMS.txt

An optional second mode accepts a materialized source root as the sole argument after verify.py. The pinned xApologies/MK-ULTRA revision is 075e32a6f5307dc493aa98c09cd217384c6545f4. The root only needs the indexed source paths with the full contents of those files. This mode checks every excerpt against the original, matches the full files and databases, and prints one additional success line. Both modes were tested during preparation.

## What the programs test

- verify.py checks the source map, original file identities and excerpt coverage. It opens four QMO databases read-only, checks the key relations, dependencies and bridge order, then runs the eight finite comparisons.
- geometry152.py rebuilds the registered two-host and four-host presentations, using the inherited contact127.py and the original R07 and R10 scripts in records. It confirms the occupied pairs and two order conventions.
- local152.py tests the separate projection and hereditary restriction cases. It enumerates 64 sets of exact endpoint observations against all 1,296 assignments on four named slots. These are possible observations under the test, without assumed admission.
- cover152.py checks all interior placements of the conditional two-host chart, all 27 possible origins of a LEFT byte across both parities, overlap label comparisons and the separate rigid four-host obstruction.
- anchors152.py tests ordered pair reconstruction given signed changes and two unordered snapshots on the full R37 graph.
- traces152.py, crossing152.py and visibility152.py test an earlier R61 example under the candidate R37 graph. These are diagnostic calculations on historical formulas. They introduce no metric coefficient, density mapping or initialization.
- portal152.py compares a common available option with agreement of selected outputs. It checks the insufficiency of endpoints and a retained prefix when selection data are missing.

## Source guide

ER152_sources.tsv indexes 109 linked page references to 44 pinned files. The qmo and records directories contain 33 complete originals. bundled.json gives their repository paths. ER152_passages.txt contains 749 indexed lines from the 11 remaining chapter and API sources. github_blobs.json records Git identifiers. sql_sources.tsv lists the additional R62, closure, R43 and R47 databases under data, the tables used and the original paths and hashes.

The original companion ZIP retains the external input receipt. The local manifest covers this published copy.

A successful replay verifies the finite statements in the tested domains. Establishing the actual occurrence bindings, native extension family, lift and transaction at P1 requires additional source evidence.
