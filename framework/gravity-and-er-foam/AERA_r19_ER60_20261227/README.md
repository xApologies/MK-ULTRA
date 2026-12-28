# aera · Research through ER60

[Checkpoint](CHECKPOINT.md) · [Seven results](ER54-60.md) · [ER60 derivation](ER60.md) · [Incoming continuity](notes/aera_ER60_Inherited_Continuity.pdf)

This snapshot adds seven reports, 71 pages, seven Python checkers and two example inputs. It extends the scientific investigation alongside the frozen r19 edition. Neither r19 nor the maintained GR/QMO has been revised by these notes.

## Find a result

The [cumulative index](INDEX.tsv) lists FO01–04 and ER01–60. Its 64 reports cover [454 pages](sources/pages.tsv) in four sibling snapshots. Resolve each row’s snapshot and document relative to the parent directory. Keep ER33, ER52, ER53 and ER60 together for a cumulative replay.

The [source index](sources/repository_links.tsv) preserves 1,088 reference occurrences including repeats and earlier interactive links. The [ER54–60 table](sources/ER60_sources.tsv) gives the 209 additions in annotation order. It retains the original GitHub pins and one external arXiv reference. The final column identifies the repository payload at the ER53 base. A blank entry indicates the external citation. These are reference counts, not counts of independent validations.

## Replay

Use Python 3.10 or later with assertions enabled in this directory. The new mathematical checks use the standard library. Install PyMuPDF for direct inspection of outline titles and source links. Earlier numerical checks use NumPy and SciPy. Full replay with the reader requires a materialized r19 PDF and PyMuPDF.

    python -I -B -X utf8 verify.py --new-only
    python -I -B -X utf8 verify.py --full --reader ../../aera/reader/aera_r19_Private_Review.pdf
    python -I -B -X utf8 checks/aera_ER59_verify.py --ledger examples/linked.json
    python -I -B -X utf8 checks/aera_ER60_verify.py --inventory examples/two_beads.json

The first command also works with this snapshot in isolation. The second invokes ER53 and its predecessors. The examples show retrospective reconstruction and pre-event shares respectively. Both use stated mathematical assumptions. No example establishes a physical transfer coefficient, a universal gravity result or an empirical observation.
