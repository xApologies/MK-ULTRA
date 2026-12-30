# aera · ER168 · Terminal occurrence and source matching

29 December 2026 · Roadmap task 1 · Frozen r19 · Following ER167

The next selected lift requires the actual preceding target with updated controls. The P1 contact alone does not supply a certified current occurrence of the tracked organization at b₀. It remains open whether the next generator requires that particular occurrence. This package preserves the conditional derivation, the source trail and the reproducible checks. It makes no change to frozen r19.

Read **aera_ER168_Terminal_Occurrence_and_Source_Matching.pdf** or its editable counterpart **ER168_decision.md**. Page 1 gives the decision. Pages 2–5 examine the source state and records. Pages 6–11 derive the source, closure and witness tests. Pages 12–14 give the two-occupant consequence, the pre-transfer decision and the ER169 question.

## Replay

Extract the ZIP and enter the ER168 directory. Use Python with its standard library, including sqlite3. Tested with Python 3.12. Leave assertions enabled. The checks run offline, use read-only database connections and execute the included original R09 verifier.

```sh
python -I -B -X utf8 verify.py
```

Compare the output with **results.txt**. Where GNU Coreutils is installed, the following optional check covers every package file except the manifest itself.

```sh
sha256sum --check SHA256SUMS.txt
```

To compare the extracts and database copies with independently materialized repository files, provide their root as an additional argument. Use the paths at [xApologies/MK-ULTRA commit 075e32a](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4) with original bytes and line endings. Only the indexed paths are needed.

```sh
python -I -B -X utf8 verify.py /path/to/materialized/repository
```

This adds one success line for the complete sources. The offline run checks excerpt line coverage. The additional run compares the text of each excerpt and the hashes of the complete files with that checkout. Both runs were performed during preparation.

## Evidence

- **ER168_sources.tsv** maps 104 references across the 14 pages to their original paths, line ranges, pinned links and whole-file digests. The PDF footers link to the same material.
- **qmo/** and **records/** include 21 complete originals. **bundled.json** maps their local names to source paths. **ER168_passages.txt** contains the 1,186 cited lines from 12 longer sources. **github_blobs.json** records Git object identifiers.
- **sql_sources.tsv** indexes the Closure, R62 and R47 snapshots in **data/**. The checks distinguish a structural result from the selection of an event at P1.
The original companion ZIP retains the external input receipt. The local manifest covers this published copy.

## What the tests establish

**verify.py** checks the sources and database records, then runs **test168.py**. The fixed lower B support comes from R01. The separate R17 White-grid calculation uses its archived grid and reproduces 71,680 directed moves on 4,096 states. On a granted directed pair the R16 control finds 28 positive scalar exchanges in 140 moves. This checks the scalar projection only.

The ordered-pair control compares all 36 pairs of six labels. The 20 forks discussed in the original R34 report remain a separate archived result. The R09 checks use synthetic action words with the archived appender. They cover 511 words through length eight, every prefix cut and all 65,535 nonempty families of four-step assignments. The idempotence and graph tests examine finite cases of the proofs on pages 8 and 9. Further cases check source versions, occurrence identity and the distinction between an empty family and a nonempty family with no matching source.

The tests assign no P1 event, direction, transfer amount or physical coefficient. The two-occupant calculation assumes distinct conserved occupants and fixed support. Its exchange bits record a certified action only. The number of R47 transactions or R34 refreshes does not provide those bits.
