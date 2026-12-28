# aera · Research through ER65

[Checkpoint](CHECKPOINT.md) · [ER61–65](ER61-65.md) · [Shell origins](ER65.md) · [Read ER65](notes/aera_ER65_Shell_Origins.pdf)

What did the shell inherit? The same net gain can hide different source contributions. Under the assumptions in ER65, a full record of the three T5 operations tells us when each contribution is recoverable. The definitions alone leave the transfer amounts open.

## Navigate the series

The [cumulative index](INDEX.tsv) covers FO01–04 and ER01–65. Its 69 reports span [504 pages](sources/pages.tsv) across five sibling snapshots. Resolve each snapshot name from the parent folder, then use the document path in that row. Keep ER33, ER52, ER53, ER60 and ER65 together. The four earlier snapshots are unchanged.

The [cumulative source list](sources/repository_links.tsv) preserves 1,256 link occurrences in reading order. The [new source table](sources/ER65_sources.tsv) contains 168 of those occurrences across 32 paths. Repeated references are intentional. The digest is the file's SHA-256 in the ER60 base catalog. The link retains the original cited commit. ER61 cites an earlier revision.

## Reproduce the checks

Use Python 3.10 or later with assertions enabled and PyMuPDF installed. For cumulative replay include NumPy and SciPy. Review the scripts before executing them. From this folder the following commands check only the five new reports, then the entire series, then the entire series with the frozen PDF.

    python -I -B -X utf8 verify.py --new-only
    python -I -B -X utf8 verify.py --full
    python -I -B -X utf8 verify.py --full --reader ../../aera/reader/aera_r19_Private_Review.pdf

The final command requires the Git LFS reader. [ER65](ER65.md) explains each input and output. The local research folder can also be used with an absolute path to the verified reader. [Records](records.json) bind each of the five PDF files to its individual checker, finding and limit. [Checksums](SHA256SUMS.txt) cover every other file in this snapshot.

The series is follow-up research alongside r19. It leaves the scientific manuscript, GR/QMO and pagination untouched. No atomic profiles, fitted physical rates or new claims of quantum gravity closure are supplied.
