# aera · ER138 · The R47 source at u

Start with **aera_ER138_The_R47_Source_at_u.pdf**. The report, searchable **ER138_decision.md**, tests and their inputs belong to this installment. The original paper and repository are unchanged.

## Replay

Extract the archive. In the ER138 directory run `python -B -X utf8 verify.py` with Python 3.10 or newer and its standard sqlite3 module. Use normal assertion mode. No other packages or network access are needed. Compare stdout with results.txt. On systems with sha256sum, run `sha256sum -c SHA256SUMS.txt` to check the included files.

The runner executes the included R07 and R10 Python source snapshots in records/. It reconstructs the A–B and four-host charts with contact127.py. The new source138.py opens the closure database in read-only mode, checks the structural and calibration entries, and tests the finite claims. The archive includes the relevant original QMO data. A successful replay verifies these checks. It makes no physical realization claim.

## Scope of the tests

- The 48 presentations of the cube are the six axis orders times eight binary origins. They are a comparison of coordinates, not proposed changes to the host.
- The ordered profile space, the optional symmetry test for the partial readout, and the diagnostic E089/E091 product all have their own domains. The E091 probe amplitudes are neither evaluated nor imported into the theory.
- The distance table uses the conditional R37 model. The 36 profiles, 144 primitive directed crossings and 16 masks per source are logical possibilities before operative restrictions. No frequencies are inferred.
- The 1,512 rational samples check the chart transition identity, including the middle of the interval. They do not assign an anchor at u. The 64 arrow comparisons check exact set intersection before projection.
- The companion note and report give the analytic proofs. The runnable checks do not certify the existence or nonexistence of a physical portal.

## Provenance

The cited repository revision is [075e32a6f5307dc493aa98c09cd217384c6545f4](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4). The r19 citations refer to the frozen chapter sources. The report continues the supplied ER137 PDF and the admission priority on page 2 of Astraeus’ roadmap.

- ER138_sources.tsv links report pages to 107 specific passages. The links identify file and line bounds. github_blobs.json records Git blob identifiers. At build time complete bytes were checked against the indexed SHA-256 values and Git blob identifiers.
- records/ holds eight full contact, lift and Fusion documents. ER138_passages.txt covers the remaining cited text with original line numbers and normalized line endings. The offline index check verifies coverage, with full-file digest checks for the supplied complete originals. Complete external files can be checked at the pinned revision.
- qmo/ holds the original closure SQLite database, chromatic lift, equations, authority and closure ledgers and diagnostic source records. qmo_sources.json records the pinned paths, Git blob identifiers and digests. The same chromatic formula has different numbers in the written ledger and the database. Verify by handle and expression.
The original companion ZIP retains the external input receipt. The local manifest covers this published copy.
