# Restore the MK-ULTRA research collection

[Open the organize-20261231-r2 release](https://github.com/xApologies/MK-ULTRA/releases/tag/organize-20261231-r2) to get the data for this snapshot. The Git source archive contains the recovery tools. The release assets contain the research files. This edition has 2,070,312 file paths, 102,755 directories and 502,110,539,185 file bytes. Repeated contents are stored once, with every original relative path recorded.

Every indexed path is designated PUBLIC. The [ER200 supplement](../../framework/aera/research/er200-metric-recovery/README.md) records the conditional metric reconstruction and its limits.

## What you need

Use the [tagged reader and catalog](https://github.com/xApologies/MK-ULTRA/tree/organize-20261231-r2/recovery/organize) together. A Git clone alone omits the release data. Downloading the complete snapshot also requires two [upstream software archives](EXTERNAL.md), totaling 56,397,021 bytes. The reader fetches them automatically with `--online` when the selection needs them. It checks both archive digests and each restored file before use. No software installation is needed.

Nine indexed paths depend on these downloads. The official NumPy 2.3.5 wheel restores the wheel itself and six matching MSVCP140 DLLs. The Pandoc 3.14 release restores its ZIP and executable. The parts carry zeros in exactly those four distinct software ranges. The path index retains every original length and digest. Keep both verified archives in the cache for future offline restores. A missing upstream file without an exact cached copy prevents a full restoration. Other selections remain available.

[Access designation](PUBLIC.json) · [Software sources and notices](SOURCE_GUIDE.md) · [Recovery map](external.json) · [Catalog checksum](catalog.sha256)

## Find a project or document

Use Python 3.12 from this directory. Verify that your copy of the catalog comes from the intended repository revision. The commands below use a Linux shell. The first command with --online downloads and checks the path index. Searching the index afterwards works offline.

```sh
mkdir -p "$HOME/mk-release-cache"
CACHE="$HOME/mk-release-cache"
PIN=ebfac8dfecb38f2dd097a9c60002360dab6106165a18ea927e16d67720bb6078
python3 -I -B recover.py --catalog catalog.json --sha256 "$PIN" --assets "$CACHE" --online --list > "$CACHE/paths.txt"
python3 -I -B path_index.py ER200 --paths "$CACHE/paths.jsonl.gz" --sha256 b9eee43881328b396984666712af55edf56aeaf363eac3e3a8fcaca21e363e2f --limit 25
```

## Restore one file or directory

Replace the quoted value with a path from the list, using forward slashes. Paths start inside the original _organize directory. This command fetches only the required data parts and preserves the selected path inside the output directory. Each part contains up to 1,000,000,000 bytes.

```sh
python3 -I -B recover.py --catalog catalog.json --sha256 "$PIN" --assets "$CACHE" --online --path "aera_ER200_metric_recovery_20261231/README.md" --out "$HOME/mk-selection"
```

## Restore everything

Use an empty destination name that does not exist, outside any Git working tree. Use case-sensitive Linux storage, including a native WSL filesystem on Windows. Some original names are reserved on Windows. Plan for 253,765,358,459 cache bytes and 502,110,539,185 restored file bytes plus filesystem overhead and room for all directories. Use a cache on a filesystem supporting hard links.

```sh
python3 -I -B recover.py --catalog catalog.json --sha256 "$PIN" --assets "$CACHE" --online --out "$HOME/_organize"
python3 -I -B verify_snapshot.py --catalog catalog.json --sha256 "$PIN" --assets "$CACHE" --root "$HOME/_organize"
```

The tool checks each asset and rereads every restored file. A fully successful run prints the restored totals and exits with code zero. If interrupted, keep the checked download cache and use a fresh output directory. Leave out --online to use downloaded assets only. A checksum failure needs investigation before reusing that asset.

Historical project data includes nested repositories, scripts and earlier research versions. Inspect them as data before use. Do not execute restored programs or enable hooks automatically. The snapshot preserves file bytes, names, paths and empty folders. It makes no claim about permissions, timestamps, alternate streams or Windows filesystem metadata. Inclusion documents the research record and does not validate individual claims or supersede the frozen r19 baseline.

## Directory guide

The snapshot preserves 6,842 empty directories and 1,680,905 repeated file paths by content. The table counts folders including each listed top-level directory. Use a case-sensitive Linux filesystem to preserve names that Windows reserves.

For the ER200 metric supplement, use this path with the retrieval command above.

    aera_ER200_metric_recovery_20261231

The archived detector worksheet identifies P2600410-v1, by the LIGO Scientific, Virgo and KAGRA collaborations, under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Its recalculated quantities and indicators remain identified in the worksheet. Other works retain their own terms.

| Top-level name | Folders | File paths | File bytes |
|---|---:|---:|---:|
| <code>.complete-stage-a57e920c</code> | 1 | 0 | 0 |
| <code>.ct-a57e920c</code> | 1 | 0 | 0 |
| <code>.ct-pub-gr</code> | 1 | 0 | 0 |
| <code>.tome-r01-tests</code> | 1 | 0 | 0 |
| <code>_qtmp_20261202</code> | 1 | 0 | 0 |
| <code>aera</code> | 1,408 | 14,303 | 732,628,309 |
| <code>AERA_Configuration_Lift_Recovery_r01</code> | 190 | 978 | 943,504,187 |
| <code>aera_Conventional_Notation</code> | 15,152 | 1,178,817 | 261,737,701,211 |
| <code>aera_Corridor_Geometry</code> | 320 | 8,452 | 3,052,012,137 |
| <code>aera_Editorial_Finishing</code> | 9 | 22 | 1,380,354 |
| <code>AERA_ER120_Prepublication_71673028</code> | 1 | 8 | 24,342,159 |
| <code>AERA_ER131_Prepublication_dbe8e0e0</code> | 1 | 7 | 10,448,684 |
| <code>aera_ER200_metric_recovery_20261231</code> | 1 | 8 | 593,614 |
| <code>AERA_EXHAUSTIVE_PUBLICATION_AUDIT</code> | 659 | 12,395 | 2,709,391,820 |
| <code>AERA_Final_Author_Notation_Review_r01</code> | 7 | 26 | 1,777,416 |
| <code>AERA_Final_Author_Proofreading_r01</code> | 416 | 9,719 | 4,207,219,671 |
| <code>AERA_Final_Author_Proofreading_r02</code> | 188 | 7,886 | 2,897,836,526 |
| <code>AERA_Final_Author_Proofreading_r03</code> | 176 | 7,817 | 2,678,483,445 |
| <code>AERA_Final_Author_Proofreading_r04</code> | 183 | 7,847 | 2,879,658,053 |
| <code>aera_forensic_preservation_audit</code> | 119 | 1,030 | 1,011,721,452 |
| <code>aera_full_tome</code> | 876 | 7,162 | 6,422,594,240 |
| <code>AERA_GITHUB_075e32a6</code> | 1 | 10 | 2,497,356 |
| <code>AERA_GITHUB_0d67fad8</code> | 1 | 13 | 4,873,115 |
| <code>AERA_GITHUB_3b0c4e51</code> | 1 | 11 | 3,393,063 |
| <code>AERA_GITHUB_6acaca58</code> | 1 | 7 | 1,687,120 |
| <code>AERA_GITHUB_755e4e7c</code> | 1 | 13 | 3,976,794 |
| <code>AERA_GITHUB_76f5d334</code> | 1 | 9 | 2,511,322 |
| <code>AERA_GITHUB_9219edff</code> | 1 | 6 | 34,216 |
| <code>AERA_GITHUB_97b4b6cc</code> | 1 | 6 | 35,748 |
| <code>AERA_GITHUB_af5fd5d1</code> | 1 | 6 | 36,411 |
| <code>AERA_GITHUB_c8d9f67c</code> | 1 | 6 | 30,446 |
| <code>AERA_GITHUB_d6d60fbd</code> | 1 | 6 | 27,061 |
| <code>AERA_GITHUB_dd107ad4</code> | 1 | 8 | 119,340 |
| <code>AERA_GITHUB_fe0383ff</code> | 1 | 4 | 17,610 |
| <code>aera_Human_Facing_Editorial</code> | 519 | 28,314 | 7,481,867,314 |
| <code>AERA_Illustrated_Edition</code> | 880 | 30,859 | 9,290,862,846 |
| <code>AERA_Illustrated_Edition_TimeSpace_r01</code> | 481 | 11,133 | 3,277,092,976 |
| <code>AERA_Illustrated_Edition_TimeSpace_r02</code> | 412 | 10,162 | 4,509,459,017 |
| <code>AERA_Illustrated_Edition_TimeSpace_r03</code> | 486 | 8,124 | 3,868,069,246 |
| <code>AERA_Illustrated_Edition_TimeSpace_r04_Foreword</code> | 192 | 5,629 | 2,724,700,537 |
| <code>aera_Incompleteness_Repair</code> | 287 | 15,525 | 4,568,919,427 |
| <code>aera_Mathematical_Lexicon</code> | 30,050 | 218,250 | 19,290,315,590 |
| <code>AERA_Mathematical_Recovery_20261202</code> | 687 | 10,725 | 5,831,138,651 |
| <code>AERA_Mathematical_Recovery_r02</code> | 368 | 8,886 | 3,898,779,560 |
| <code>AERA_Native_Configuration_Correspondence_r01</code> | 200 | 1,058 | 844,894,790 |
| <code>AERA_Native_QMO_Reconciliation_20261202</code> | 444 | 3,800 | 787,942,649 |
| <code>AERA_Native_UV_Horizon_Restoration_r01</code> | 5 | 22 | 115,875,561 |
| <code>aera_Nature_Corridors</code> | 159 | 7,810 | 2,188,379,992 |
| <code>aera_Nature_Visual_Atlas</code> | 190 | 7,736 | 2,611,712,375 |
| <code>aera_publication</code> | 25,305 | 146,717 | 28,389,194,780 |
| <code>AERA_QMO_Dependency_Repair_r01</code> | 193 | 922 | 847,444,130 |
| <code>AERA_QMO_Dependency_Repair_r02</code> | 188 | 903 | 843,793,213 |
| <code>AERA_r02_Bounded_Claims_Review_01</code> | 15 | 97 | 9,276,206 |
| <code>AERA_r19_ER120_20261229</code> | 45 | 491 | 20,088,862 |
| <code>AERA_r19_ER131_20261229</code> | 25 | 229 | 4,732,792 |
| <code>AERA_r19_ER33_20261227</code> | 13 | 101 | 8,602,607 |
| <code>AERA_r19_ER52_20261227</code> | 5 | 54 | 3,329,391 |
| <code>AERA_r19_ER53_20261227</code> | 5 | 15 | 394,097 |
| <code>AERA_r19_ER60_20261227</code> | 5 | 28 | 1,502,424 |
| <code>AERA_r19_ER65_20261228</code> | 5 | 25 | 1,293,842 |
| <code>AERA_r19_ER70_20261228</code> | 5 | 27 | 1,368,873 |
| <code>AERA_r19_ER75_20261228</code> | 5 | 27 | 1,311,182 |
| <code>AERA_r19_ER82_20261228</code> | 5 | 36 | 1,808,966 |
| <code>AERA_r19_ER90_20261228</code> | 5 | 39 | 2,016,813 |
| <code>AERA_r19_ER96_20261228</code> | 4 | 32 | 1,643,692 |
| <code>AERA_r19_ER_20261227</code> | 9 | 70 | 5,116,686 |
| <code>aera_s0_s4_review</code> | 9 | 73 | 2,577,856 |
| <code>aera_Structural_Publication</code> | 617 | 28,885 | 8,269,279,439 |
| <code>aera_Theory_Paper_Symbol_Integration</code> | 452 | 33,928 | 6,529,848,682 |
| <code>GR_QMO_API_FULL_v1_0_0</code> | 105 | 533 | 341,973,862 |
| <code>mathematical-atlas</code> | 6,793 | 50,019 | 37,260,410,146 |
| <code>MK_Ultra_Scrutiny</code> | 41 | 158 | 12,714,430 |
| <code>MK_Ultra_Tome_Repair</code> | 903 | 9,207 | 4,269,540,719 |
| <code>publication-audits</code> | 6 | 21 | 7,312,202 |
| <code>publication_runs</code> | 10,126 | 56,537 | 16,070,126,331 |
| <code>r16</code> | 359 | 28,286 | 5,827,139,711 |
| <code>r16-control</code> | 1 | 11 | 169,401 |
| <code>r16-progress</code> | 1,054 | 37,243 | 5,914,489,473 |
| <code>r17</code> | 436 | 11,501 | 7,903,494,907 |
| <code>r18</code> | 386 | 20,174 | 10,884,890,833 |
| <code>r19</code> | 444 | 18,748 | 6,422,141,665 |
| <code>sync_local_01</code> | 101 | 553 | 784,025,792 |
| <code>tmp-r03-regression</code> | 1 | 0 | 0 |
| <code>· Root files</code> | 0 | 7 | 846,941,769 |
