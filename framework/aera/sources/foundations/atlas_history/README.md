# Atlas of Becoming · Notebook recovery

The [foundational report](../../../../../api/gr-qmo/sources/The_Atlas_of_Becoming_Foundational_Research_Report.pdf#page=67), page 67, §E.1, identifies v2.5.0 by byte count and SHA-256. The original saved source matches both measures. It contains Notes 001–030 and the retained repair appendices. Its 341,787 bytes have digest 30b8245e0b2500de34733a572037145b2f2ced39429be89afd4e87ad1de37985. This confirms source identity at the byte level. It establishes no historical authorship or scientific validation.

The [v2.5.0 reading copy](../ATLAS_OF_BECOMING_LIVE_MODEL_v2.5.0.md) follows the same portable path convention as [v2.5.1](../ATLAS_OF_BECOMING_LIVE_MODEL_v2.5.1.md). Both replace the same five temporary directory references with original-inputs. The portable digest differs from the original. The restoration utility reverses those substitutions in memory, validates both originals and checks that the earlier notebook is an exact prefix of the later one. The first header is historical. Locate the 2.5.0 checkpoint near the end of Note 030.

The [checkpoint table](checkpoints.json) identifies 16 independently saved earlier notebooks by their exact lengths and digests. All are prefixes of v2.5.0. One separately saved repair JSON matches an embedded slice. Byte offsets start at zero. With Python 3.10 or newer run from this directory.

    python -I -B -X utf8 restore_atlas.py

To write the 18 verified notebooks and one JSON result locally, append --out and a new directory path outside the checkout. Existing directories are refused. This program executes no embedded notebook code. The outputs are archival evidence. Their original working paths are retained only in restored copies.
