# aera · ER151

Start with aera_ER151_R34_Boundaries_and_the_Common_Lift.pdf. ER151_decision.md gives the extended derivations, conditional assumptions and the next source question for ER152. This is a standalone research increment following ER150. It makes no changes to the repository or frozen r19.

## Reproduce

From the unpacked ER151 directory run the following with Python 3 and its standard sqlite3 module. The tested version is Python 3.12.16. Leave assertions enabled. No network or third-party packages are needed.

    python -I -B -X utf8 verify.py

Compare the output with results.txt. Where sha256sum is available the following command checks every other file in the package.

    sha256sum --check SHA256SUMS.txt

An additional mode takes a materialized source root as the only argument to verify.py. The pinned xApologies/MK-ULTRA revision is 075e32a6f5307dc493aa98c09cd217384c6545f4. Only the indexed paths are required. The additional mode checks complete file hashes, every excerpt and all four databases and emits an extra success line.

## What is tested

- verify.py checks receipts, indexes, database integrity and the recorded QMO results before running the six comparisons.
- geometry151.py rebuilds the two-host and four-host charts using the registration records and contact127.py. It recovers the paired arms, the exposed axis and outer versus inner order.
- forks151.py compares the ER148 grid with all eight examples printed by R29. It checks precisely when observing labeled endpoint changes distinguishes the two update classes or the individual move.
- anchors151.py tests whether all coordinates remain at the six exact interior anchors. The inherited comparison is deliberately conditional.
- records151.py verifies the 304 earlier moves with the inherited marked148.py routine. It compares both diagonals of a single test square, verifies the table of 160 cases, tests past refresh information and checks the minimum support to touch two distinct pairs. Use the supplied driver, which imports the local module in isolated mode.
- slots151.py tests whether directed basin changes or a loop of registrations identify the underlying argument order with or without a bound display convention.
- history151.py checks alignment and common support of direction sets. A single coarse direction can have several lift witnesses.

The three inherited inputs are contact127.py, marked148.py and preferred_moves.tsv. In record_comparison.tsv the a and b columns denote the original grid values in (a,b,b,a). Donor and receiver are row-major indices from 0 to 3. The four after columns have the same row-major order. J is simultaneous complement and rho J adds argument exchange. This is a comparison of two diagonals in one finite square. No numerical state has been assigned to a P1 null or either actual host.

## Provenance

ER151_sources.tsv contains 98 report references to 43 pinned files. The qmo and records directories hold 34 full originals. bundled.json maps them to the source tree. The original R07 and R10 registration verifiers are stored as text and executed by the replay. ER151_passages.txt supplies 830 indexed lines from nine chapter files. github_blobs.json records the Git identifiers. The offline check verifies included originals and excerpt coverage.

sql_sources.tsv lists four additional QMO databases, their table names, links and hashes. The program opens them read-only. The R32 result is a cross-check between its printed distribution, the historical database and later assessments. The actual R32 filter and the exact R34 implementation are not claimed as regenerated. The new observation theorems are separate calculations.

The original companion ZIP retains the external input receipt. The local manifest covers this published copy.

A passing replay verifies the finite and conditional claims only. The physical occurrence, operative selector and a common lift at P1 remain to be established.

