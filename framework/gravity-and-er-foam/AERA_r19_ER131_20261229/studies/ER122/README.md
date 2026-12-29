# aera · ER122 · Reproduction guide

Begin with aera_ER122_The_Shared_Null_Transition.pdf. Page 4 constructs the reversible contact descriptions. Pages 9–12 test composition, admissibility, endpoint readout and the invariant primitive address. ER122_decision.md records the precise boundary for ER123.

## Offline replay

Extract the archive. From the ER122 directory run these commands with Python 3.10 or newer, assertions enabled. No installed scientific packages or network access are needed.

```sh
sha256sum -c SHA256SUMS.txt
python -B -X utf8 verify.py
```

Compare standard output with results.txt. The driver checks the included R01, R07, R09, R10, seed lift and assembly source files against ER122_sources.tsv. It executes the two original reference programs stored as text. To reproduce the finite tests, keep those filenames and the records directory intact.

| Module | What it tests |
| --- | --- |
| orientation122.py | R07 extensions, cube orientations and whole-chart return conditions |
| descent122.py | Original overlaps, recovery of ordered records and minimum address information |
| square122.py | Host permutations, partial composition and symmetries of the joined cubes |
| identifications122.py | Consequences of four possible position quotients |
| action122.py | Layer signs, matched arms, isolated swaps, A3 tables, selectors and endpoint parity |

## Provenance and limits

The 72 links in ER122_sources.tsv refer to xApologies/MK-ULTRA revision 97b4b6cc9476ea427347312d66c4a4512e3d8772. Each source digest covers the entire referenced file. The links were assembled using the pinned paths, full-file digests and local line ranges. The frozen manuscript and API are external inputs. They are unnecessary for executing the finite checks.

The external digests in inputs.sha256 refer to the original workspace. The uploaded ER121 PDF and the earlier exported copy differ at the byte level. All 13 pages rendered identically in a same-scale comparison, and all 73 link destinations agreed page by page. The archive manifest SHA256SUMS.txt covers the internal files except itself.

The finite comparisons establish implications of the declared inputs. They cannot supply a missing physical state, admissibility predicate, update or measurement. No changes were made to the frozen manuscript or the source repository.
