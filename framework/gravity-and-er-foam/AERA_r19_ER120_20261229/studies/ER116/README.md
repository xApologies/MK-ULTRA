# aera · ER116 · Offline checks

The 14-page paper is aera_ER116_The_Active_Boundary.pdf. For the exact P1 and P3 comparison see page 12 and the single-registration rows of R10_registers.tsv. ER116_decision.md contains the findings and the ER117 continuation.

## Replay

Extract the archive, enter the ER116 directory and run Python 3.9 or newer with assertions enabled. The checks use only the standard library.

```sh
python -B verify.py
```

For an integrity and output comparison with GNU core utilities, use the following commands.

```sh
sha256sum -c SHA256SUMS.txt
python -B verify.py > ../replay.txt
diff -u results.txt ../replay.txt
```

## What each test covers

- verify.py checks coverage of all report pages and the bundled source digests against ER116_sources.tsv. It validates the R01 placement and runs the unchanged R10 verifier, including its existing assertions. The original code is stored as R10_verifier.py.txt.
- readout116.py rebuilds the R01 pair counts on the R10 representation and the exact table of all 16 registers. It checks preservation of labels, inability of the population to decide individual port permissions, and the forced decision criterion on all 15 nonempty sets of paired Boolean permissions.
- assignment116.py checks the static square, 65 ordered prefixes, 64 appends, and the 20 choices per label of monotone deletion supports on subset contexts. It also checks 18 visibility and support cases plus nine matched generator status comparisons. Its internal labels 0 through 3 refer to P1 through P4.
- prefix116.py uses labels 1 through 4. At A, B, C and D the compared pairs are (1,3), (1,4), (2,4) and (2,3). A one uses the displayed order, a zero reverses it and None leaves it unspecified. The script checks the 81 local specifications, all 292 legal combinations of a specification and a prefix ready for P1, and examples separating fixed languages from a change to a language.
- boundary116.py checks the register map, the impossibility of the indicated prefix map, the P1-first alternative and its recovery counts. It tests the two-function result on every 2 by 2 support with two abstract output labels, then enumerates equality patterns of (34.375) and the restricted handedness test. These finite checks complement the general arguments in the report.

No script simulates the physical environment. The examples test logical implications and show where a proposed inference would need further information. All counts are exact under the listed hypotheses.

## Sources

ER116_sources.tsv indexes 90 linked passages at GitHub revision 97b4b6cc9476ea427347312d66c4a4512e3d8772 of xApologies/MK-ULTRA. The report build checked each source file against the retained repository manifest and validated the page links, bookmarks and page bounds. Access to the repository is needed to open unbundled sources. The contact record, square verifier, R08 definitions and proofs and R10 definitions are unmodified source bytes under local names. The two ER115 PDFs in inputs.sha256 are different files with matching page text and rendering. The list identifies external predecessors separately from the enclosed material.

SHA256SUMS.txt covers the archive contents except the checksum list itself. The original r19 edition and the repository were left unchanged.
