# aera · ER106 · Transport through the Genesis seed

Read aera_ER106_Seed_Transport.pdf first. Pages 1–4 separate the address map, History and residue. Pages 5–8 derive the conditional chirality and corner maps. Pages 9–13 give the selected-lift, identity and receiver tests. Pages 14–16 audit the earlier evidence, give the decision rule and specify ER107. ER106_decision.md is a standalone continuation note.

## Offline replay

Extract the archive and enter ER106. Use Python 3.10 or later with the standard library and assertions enabled. The reference run used Python 3.12.16. No network access or package installation is required.

```sh
sha256sum -c SHA256SUMS.txt
python -B -u verify.py
```

Expect 29 PASS lines and the completion message. The reference output is in results.txt.

- evidence.py checks the source record hashes, replays the original R07 to R10 Fusion checks and compares the R08 to R10 transcripts. It runs the two hypothetical B words through the R09 provenance routine, reads the R43 database in immutable read-only mode, checks the R32 tally against later reports and checks the E012 and E032 tables. The archived API source is stored as text and is never started.
- pushout.py tests the shared point, all eight label-preserving retractions, their two injective restrictions on B, the pair and square folds, the ancestry tags and 6,144 source/label permutations.
- reversal.py enumerates compatible square maps, the local turn sign and all reachable endpoint/exchange-parity pairs. The parity test presupposes an identity-or-mirror action aligning the traveling hand to the host.
- itinerary.py checks the four-state and six-state descriptions, both senses, the minimum hand windows, 1,000 step-count controls and 18,496 paired periodic-orbit tests.
- transport.py tests all 16 endpoint-subset pairs in the mirror comparison and 6,561 four-seed label assignments drawn from three abstract symbols. It verifies the source counterexample and invariance of the reduced site data under exchange of B corners in all 24 seam orders. Neither the abstract symbols nor the finite test sizes are model coefficients.

## Interpreting the checker

The functions in transport.py are conditional certificate checks. Use matchings for a complete two-corner comparison, verdict for existence across per-route rows of gate results, and check_record for a fixed three-event route from B0 with an intermediate occupied occurrence. Each row must belong to the same actual path. Supply True for a certified pass, False for a demonstrated failure and None for unknown. Exclusion of every possible path requires an exhaustive domain. A passing row supplies no rule for choosing between multiple successful paths.

The example checker uses exact joins of fully provided records, one event per stage, and a common identity-class convention. The caller must establish the semantic validity of the class labels, controls, each supplied gate and comparison. An opaque receiving context denotes the complete required final control comparison. The receiver's own History need not literally equal the incoming History. Uses requiring a change of representative, joint operations or a stronger persistence claim need the further proofs described in the report. The positive and negative code examples are logic controls only.

## Provenance

ER106_sources.tsv indexes 96 source links by page, line and SHA-256 at xApologies/MK-ULTRA revision 97b4b6cc9476ea427347312d66c4a4512e3d8772. The 28 supplemental references in records.tsv point to unchanged evidence in records and fusion. The rest of the report links to frozen r19 chapter files. fusion.sha256 covers the Fusion inputs. inputs.sha256 identifies the 22 originating inputs, including the attached ER105 report and its earlier package. Those paths are unnecessary for replay. SHA256SUMS.txt covers every distributed file except itself.

The report distinguishes archival calculations from new mathematical implications and from hypothetical comparisons. No physical transport was inserted, no coefficient was fitted and no source was edited.
