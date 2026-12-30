# aera · ER170 research checkpoint

[ER170 report](studies/ER170/aera_ER170_R47_and_Relational_Propagation.pdf) · [Decision](ER170.md) · [Checkpoint](CHECKPOINT.md) · [ER132–170](ER132-170.md) · [Roadmap](../AERA_r19_ER120_20261229/ROADMAP.pdf)

R47 records the transaction and its actual target. Both B occupants can survive a guarded relational update. Delivery of that event to u through closure remains open. This research accompanies frozen r19.

## Find a result

The [index](INDEX.tsv) locates FO01–04 and ER01–170. There are 174 reports on 1,748 pages across thirteen snapshots. Each document path is relative to its named snapshot. The eight-page roadmap is separate. The [page guide](sources/pages.tsv) lists headings. The [reference table](sources/repository_links.tsv) includes 8,597 citations, seven in interactive material.

ER132–170 contribute 432 pages and [3,401 references](sources/ER170_sources.tsv) to [247 distinct files](sources/source_inventory.tsv). See the [source qualifications](PROVENANCE.md), [ER131 checkpoint](../AERA_r19_ER131_20261229/CHECKPOINT.md) and [ER96 corrections](../AERA_r19_ER96_20261228/CORRECTIONS.md). The latest decision supersedes prior proposed next steps.

## Replay

Keep the thirteen snapshot directories as siblings. From this snapshot use Python 3.11 or newer with PyMuPDF, NumPy, SciPy and SymPy. The second command needs materialized Git LFS payloads.

    python -I -B -X utf8 verify.py --replay
    python -I -B -X utf8 verify.py --replay --sources ../../.. --reader ../../aera/reader/aera_r19_Private_Review.pdf

The first command checks the cumulative indexes and replays ER132–170. The second adds the frozen reader, cited sources and earlier cumulative checks. These computations test the stated finite and conditional claims. They cannot certify that an admissible P1 realization exists.
