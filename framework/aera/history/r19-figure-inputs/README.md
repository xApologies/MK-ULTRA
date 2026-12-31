# Historical figure companion inputs

The r19 figure companion generator inherited the r12h data, amended captions, labels and artwork through subsequent source revisions, and used one additional QR derivative. Read the current r19 reader and figure companion for current captions. These older records retain their original scope, assumptions and unresolved questions.

Run `python -I -B verify_art.py PATH_TO_R19` with the path to the existing `framework/aera/r19` export. The standard-library verifier reconstructs 36 files in memory and checks all 9,807,706 bytes against the original digests. The `recover` function returns the mapping of names relative to the historical `art12` directory to verified bytes. No historical script or embedded calculation runs.

- The figure book and label table preserve 2,250 figure identities.
- The supplement records preserve the printed calculations for Figures 2.6, 2.16, 2.29, 9.43 and 10.80. Their archive fields show only basenames. Verification obtains the original relative source strings from the signed r19 placements without opening any archive path. Source excerpts, original script and drawing digests, example code and recorded outputs retain the inherited qualifications.
- The template and viewer are inert UTF-8 strings. The 27 earlier QR records are recovered from the retained prefix before the added Figure 6.34 entry. The QR vectors, two fonts and associated license come from the existing export.

This covers the historical figure inputs referenced by the supplement helper. Full replay also needs the original comparison controls, print geometry, licensed environment and predecessor registries. No fresh print, numerical result or revision to r19 is implied.
