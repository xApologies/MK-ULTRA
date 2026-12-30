# aera · ER143 · History and admissible continuation

Read [the research note](aera_ER143_History_and_Admissible_Continuation.pdf) or [the decision and proof](ER143_decision.md). The [audit map](audit_map.tsv) follows the roadmap. ER143 refines the first admission test. An actual P1 selection remains unresolved.

## Replay

Use Python 3.11 or newer with assertions enabled. The standard library suffices. From this directory run

```sh
python -I -B -X utf8 verify.py
```

Compare the output with [results.txt](results.txt). On systems with GNU coreutils, run `sha256sum -c SHA256SUMS.txt`. All computations are local. The scripts never write to the QMO or the manuscript. The complete materialized source check is optional. Supply a path to the pinned repository as the single argument to verify.py to check full source hashes, Git blob identifiers and every excerpt. Use original file bytes, including original line endings.

## Scope of the computations

- The original R07, R09 and R10 verifiers run from records/. The ER142 copy of contact127.py rebuilds the two registered comparison charts. The R09 counts use x, y1, y2, yloop, dm, x_ab and x_ba. These are the original verifier’s examples.
- test_s37.py uses the original Transduction Geometry reference runtime and ten matching registry inputs. It checks that the loader read each input, compares answers with the object table and checks the extra query arguments separately. It also checks the separate derivation registry. This is a test of the named runtime version.
- test_ancestry.py checks the reference counts, CE-RW-001 and all 39 one-extension assignments on one, two and three records. It checks the partial composition and substitution claims on the nine-record example. An unavailable extension in this example is a declared exclusion. An unknown P1 input must stay unknown.
- verify.py also runs a two-output lookup and 1,093 small layer-log controls. The symbols F, O and S denote a within-orbit entry, an orbit change without a stratum change and a change also crossing strata. The model tags changes of stratum in both relevant layers and uses original positions to merge matching duplicates. It rejects contradictory duplicates and interior gaps. Detecting a missing final entry requires independent evidence of completeness.
- crossings.py reads the original ER142 table, verifies both branch copies against the cyclic rule and uses two independent algorithms. It compares a complete ordered profile chart with a chart in which a single directed move or one whole reversible pair is unavailable. The letters s and t name the coordinates and + and − the senses. Rows in mask_tests.tsv record each removal, the counts of starting cells by shortest distinguishing request length and one shortest example from a farthest start. Shortest searches are exhaustive. Selection among equally short display examples is only for reporting.

## Evidence

[ER143_sources.tsv](ER143_sources.tsv) maps the 117 PDF references to 52 files at [075e32a6f530](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4). All cited paths were checked against the repository manifest and the Git blob identifiers. [bundled.json](bundled.json) maps 37 intact source copies to original paths. [ER143_passages.txt](ER143_passages.txt) supplies the cited lines of 15 longer sources. The offline pass checks complete bundled files and the coverage of the excerpt index. The optional pass compares the original excerpt text as well.

The original companion ZIP retains the external input receipt. The local manifest covers this published copy.

Reader locators include p. 723 for (8.5), p. 1384 for D5, p. 1405 for A16, p. 1566 for (17.9a), pp. 1724–25 for UTO-L1, p. 2256 for framed paths, p. 2460 for L7, p. 2801 for **section** 34.677, p. 3174 for the full LayerLog and p. 3198 for (34.1840).

This supplement is independent of the ER142 delivery. It makes no change to the Git repository, frozen r19, the QMO or the local archive. It introduces no fitted physical parameter.
