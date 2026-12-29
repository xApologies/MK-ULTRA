# aera · ER128 · External occupancy and the neighborhood of v

Start with aera_ER128_External_Occupancy_and_the_Neighborhood_of_v.pdf. Pages 1–5 derive the static description and the test for an operative reading. Pages 6–8 compare possible regions and the complete column condition. Pages 9–10 test active edges and the alternative restricted support. Pages 11–12 cover the witness requirements, decision and ER129. The continuation record is ER128_decision.md.

## Scope

The external column record reconstructs the original chart. Every result about neighborhoods is conditional on the named interpretation. No particular region, occupancy value, event schedule, transfer or coefficient is selected for the physical theory. The original r19 files and ER127 report remain unchanged.

## Reproduce the comparisons

Extract the archive. In the ER128 directory run the following with Python 3.10 or newer and assertions enabled.

```sh
sha256sum -c SHA256SUMS.txt
python -B -X utf8 verify.py
```

Compare the second command’s output with results.txt. The replay uses the standard library. It runs the bundled R07 and R10 verifiers before the ER checks.

| Code | What is checked |
| --- | --- |
| contact127.py | Reuses the exact ER127 chart construction from R01, R07 and R10. |
| records128.py | Reconstructs the labels and column mates and tests restrictions of a single archive. |
| regions128.py | Computes minimum direct input regions, the eight region choices and all unions of complete column blocks. |
| edges128.py | Tests which edge decisions are recoverable. Enumerates every possible connected spanning subgraph of the restricted square by first excluding isolated fills. |

## Source integrity

ER128_sources.tsv links 96 PDF citations to 18 sources at xApologies/MK-ULTRA commit 97b4b6cc9476ea427347312d66c4a4512e3d8772. It includes complete source digests and line ranges. Eight original files are in records. ER128_passages.txt retains the 831 distinct cited lines from the remaining ten source files, with original line numbers and normalized line endings.

The replay validates hashes of the eight included originals and coverage of the excerpt index. SHA256SUMS.txt checks every other file in this package. inputs.sha256 separately identifies the external continuity materials using the research workspace paths. These prior artifacts are unnecessary for replay. The supplied ER127 PDF and the prior generated copy differ in file bytes. All twelve pages matched in extracted text and rendered pixels.
