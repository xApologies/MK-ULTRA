# Verification and provenance

The checkpoint was tested with Python 3.12.16, SymPy 1.14.0, NumPy 2.3.5 and mpmath 1.3.0 using assertions. The integrity check needs only the Python standard library. Run the commands in this directory. On Windows, use a short extraction path and the local Python 3 interpreter.

```sh
python -I -B -X utf8 verify.py
python -I -B -X utf8 replay.py
```

The first checks the file manifest, stage digests, new guide links, decision tables and the twelve matching copies of the joint History. The second runs 23 inherited controls and 93 subsequent mathematical checks. The P1 study is archived and excluded from active replay. Two concurrent workers are the default. Use `--jobs 1` for serial execution.

When a materialized checkout of the [recorded revision](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14) is available, use `python -I -B -X utf8 replay.py --source PATH_TO_CHECKOUT --only-source` for the nine supplemental source replays. The delivery's top-level checker can reproduce these without a checkout and also compares the original Science 01 output table with the exact three-site calculation.

## What was checked

| Check | Recorded outcome |
|---|---|
| Inherited controls | Two ER200 metric programs, five winding, orientation and quantum programs, nine roadmap and seven evolution programs passed. |
| Later studies | All 14 isolated study verifiers passed. They ran 93 checks in total. |
| Pinned implementation comparisons | Nine replays passed on the original three QMO modules and other source inputs selected by their recorded hashes. These are controlled inputs. |
| Additional archival comparison | The three-site balance test was run again with the original work.tsv. All 45 values agreed within the rounding tolerance. The largest absolute discrepancy was approximately 7.17 × 10⁻¹⁷. |
| History and sources | The 18 × 6 reference table matches across its twelve copies. The source archive holds 613 inherited files, 47 roadmap additions and 84 further distinct files. Each is indexed by path and SHA-256. |

[Run log](registers/replay.txt) · [Source registry](registers/pinned-sources.csv) · [Per-study references](registers/source-uses.csv)

The run log is ordered by completion, so order may differ. Program counts refer to executed checks, excluding orchestration scripts. The additional table comparison repeats an existing program with its optional input. The 124 research decisions are a separate editorial count. Verification covers the recorded finite computations, source comparisons and algebraic identities. Analytical arguments still require proof review. No observational data, physical admission or universal stability claim follows from passing software tests.

## Historical file conventions

The compact repository tree includes selected inherited research and all files in each later study. For historical instructions referencing the old root, use the original cumulative archive in the separate recovery package. The source file named aera_8820.md is a copy of the [Science 01 study](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/research/science01/run/foam/results.md). Its original relative links resolve within the pinned repository. Use that version when browsing linked tables outside this selection. For P1, use the archived logs and original dependencies. The active stage numbers are independent of old folder numbers.
