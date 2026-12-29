# aera · ER115 offline verification

The 14-page report gives the derivations. Page 3 explains the eight comparisons in P1_pairs.tsv, pages 5–8 give the compatibility and information tests, and pages 12–14 locate the missing environmental action. The continuation record is ER115_decision.md.

## Run the checks

Extract the archive and enter ER115. Use Python 3.9 or newer with assertions enabled. Only the standard library is needed. The verifier checks file digests before executing the original R10 verifier.

```sh
python -B verify.py
```

Expected output is in results.txt. To verify all files and compare the run with GNU core utilities, use the commands below.

```sh
sha256sum -c SHA256SUMS.txt
python -B verify.py > ../replay.txt
diff -u results.txt ../replay.txt
```

## Scope of each calculation

- witness115.py checks the actual R01 contact and all 16 R10 subregistries. It derives the partner involution and eight mixed comparisons per seam. R10 indices 2 and 3 simply enumerate the occupied pair. The P1 addresses come directly from the R01 matrices. The file also verifies common extensions and restrictions of exit sets.
- compatible115.py tests overlap compatibility, the four-host consistency criterion, the two-corner B comparison and formal composition with a matched middle. Its two abstract labels are logical tests only.
- turns115.py checks all 256 tables retaining the same-host graph comparisons and all 15 partitions of four arrival records. These are tests of which distinctions a proposed rule must retain.
- profiles115.py tests ordered coarse profiles assuming the mixed boundaries have already been admitted. No actual six-basin assignment is inferred.
- history115.py enumerates all 16 four-host order signatures and compares all 24 registration words with recursive construction of their legal prefixes. The bits follow A, B, C, D and mean P1 precedes P3, P1 precedes P4, P2 precedes P4 and P2 precedes P3. A zero reverses the respective comparison.
- verify.py checks the source records and the R32 discrepancy against R33 and R34. This is a check of statements in the archive. No new execution of the historical experiment is claimed.

## Provenance

ER115_sources.tsv links 93 passages to xApologies/MK-ULTRA at revision 97b4b6cc9476ea427347312d66c4a4512e3d8772. The report build checked file digests, line ranges, rendered pages, bookmarks and links. The offline verifier checks coverage and the bundled source digests. Reading other linked originals requires repository access.

contact.json and R10_verifier.py.txt are unmodified source records. The records directory contains the original bytes of the R01 and R05 derivations, R10 definitions, and the historical R32, R33 and R34 reports under shorter names. inputs.sha256 identifies external predecessor artifacts. SHA256SUMS.txt covers the enclosed files except itself.

These tests do not postulate any transition rate, arbitrary support, physical generator or route. The manuscript and repository were left unchanged.
