# aera · ER148

Read aera_ER148_T1_T2_and_the_Shared_Null.pdf first. ER148_decision.md contains the proofs, the test for an individually forced parent link, and the question for ER149. This is a standalone ER148 supplement to ER147. It leaves the repository and frozen r19 unchanged.

## Offline replay

Unpack the archive, enter ER148 and run the following command with Python 3 and SymPy available. The verified environment used Python 3.12.16 and SymPy 1.14.0. The scripts need no network after installation. Keep assertions enabled.

    python -I -B -X utf8 verify.py

Compare the output with results.txt. On systems with sha256sum, verify file integrity with

    sha256sum -c SHA256SUMS.txt

For full source verification, give verify.py the path to a materialized checkout of xApologies/MK-ULTRA at 075e32a6f5307dc493aa98c09cd217384c6545f4 as its sole argument. Only the cited repository paths are required. This adds one line reporting the source comparison. Both modes were tested.

## What the scripts check

- verify.py checks the source index, reconstructs the four-address grid, reads the archived examples, rebuilds the preferred move ledger and tests all second-edge repair candidates on the registered charts. It runs the other calculations.
- contact127.py is the inherited chart construction used in ER147. The records directory includes unmodified R07 and R10 registration verifiers and registration data. The verifiers run locally as Python source.
- marked148.py calculates the orbits before and after fixing a corner and the next exact repair. It checks grids with denominators 1 through 12.
- preferred_moves.tsv records all 304 first winners on the archived grid. Values a, b and delta are integers in units of one seventh. The site order is 00, 01, 10, 11. Sign preservation compares the two diagonal sums against their initial ordering. The ledger retains all ties.
- anchor148.py compares a pair restricted to six exact anchors with single-coordinate torus steps. recover148.py checks identifiability from separately addressed midpoint changes.
- joint148.py checks the two orders, midpoint shifts, source accounting and alternating-cycle criterion. The finite patterns distinguish forbidden cells, allowed zero cells and positive cells.
- routes148.py finds the minimum supports subject to paired changes. partners148.py checks distances and two parent assignments with the same ordered scalar trace. packets148.py enumerates the minimum four-edge events, the 64 support triples and the additional reflection constraints.

## Evidence

ER148_sources.tsv indexes 104 links across 14 report pages. The 24 complete sources in qmo and records are mapped in bundled.json. ER148_passages.txt contains 688 indexed lines from 13 further sources. github_blobs.json lists Git blob identifiers. Offline verification checks the full bundled sources and excerpt line coverage. With the materialized checkout, it also compares every full digest and each excerpt with the source body.

The original companion ZIP retains the external input receipt. The local manifest covers this published copy.

## Scope

The charts, individual White transfers, imposed diagonal equalities and minimum-support constructions are conditional comparisons. They are not proposed physical laws. A PASS means the stated check succeeded in its declared domain. No coefficient, positive step size, choice among ties, scheduling rule, or White value for a registered null is supplied as a physical input.

