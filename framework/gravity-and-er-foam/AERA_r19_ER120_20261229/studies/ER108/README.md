# aera · ER108 reproducible checks

Read the enclosed research note first. The decision record carries the question to ER109. Pages 2–6 separate a remembered digit from an occupied address and test the History word. Pages 7–9 give the graph counts, reversal obstruction and possible sources of a veto. Pages 10–11 isolate the archival replay. Page 12 applies the test to B.

## Offline reproduction

Extract the ER108 folder and open a terminal there. Use Python 3.9 or newer with assertions enabled. The main calculation uses only the standard library. The independent historical check requires NumPy. No network or compilation is required.

```sh
python -B verify.py
python -B H2/check_h2.py
```

The expected console outputs are results.txt and H2/results.txt respectively. For an exact comparison on a system with GNU core utilities, run the following from the same folder.

```sh
sha256sum -c SHA256SUMS.txt
python -B verify.py > replay.txt
diff -u results.txt replay.txt
python -B H2/check_h2.py > h2_replay.txt
diff -u H2/results.txt h2_replay.txt
```

## What the files test

- contact.json and R10_verifier.py.txt are unmodified R01 and R10 records indexed by ER108_sources.tsv. The verifier text is reference material only. The current tests read the contact and use the ER107 chart. A[01] and B[01] are different occurrences.
- verify.py tests literal digits, prefix recovery, all nine patterns of prefix availability for the two words, endpoint saturation, all 16 two-direction corner relations and the fixed graph counts. reciprocity.py counts the graphs independently and checks the complementary rule as well. The mask values are logical presence or absence.
- directed_graphs.tsv lists all 256 subsets of eight directed edges. Each edge column names source and destination on B. A 1 in reciprocal means every edge has its reverse. For each entrance, through requires a nonempty two-edge passage set containing only the matching branch. also_first further requires only the matching first move. also_next further requires that the visited corner can go only to the opposite port. The both fields are the intersections of the corresponding entrance tests. These are cumulative constraints, not probabilities. Rebuild the table with python -B verify.py --table in a working copy.
- The H2 folder includes a second check, six project inputs and its own source index. It reproduces archived constants only within the original numerical example. It assigns none to B. A numerical tolerance is used solely for floating point comparison to the historical ledger.
- ER108_sources.tsv indexes the 75 PDF links by page, repository path, line range and source digest. The revision for this check is xApologies/MK-ULTRA at 97b4b6cc9476ea427347312d66c4a4512e3d8772. All cited files match the retained manifest. The older baseline and the historical reconstruction are distinguished from the current frozen paper.
- inputs.sha256 identifies external research inputs, which are separate from this archive. The standalone saved roadmap and its ER98 archive copy have different byte encodings. All eight pages agree on extracted text and rendered pixels. The archive copy matches the ER107 input digest. SHA256SUMS.txt covers all enclosed files apart from itself.

The examples prove implications in their stated domains. They do not manufacture the missing Bandwidth word family, an independent receiver witness or a physical metric response.
