# Earlier ER research checkpoints

These three checkpoints document the research before its consolidation into ER33 and ER170. Each recipe restores the original files and checksum list, including any historical limitations and suggested next steps. The active research remains the [ER200 series](../AERA_r19_ER200_20261230/CHECKPOINT.md). No historical recommendation here changes the theory paper or the latest assessment.

| Checkpoint | Original report scope | Files including inventory | Public basis |
|---|---|---:|---|
| [First register](ER16.json) | FO01–04 and ER01–16 | 70 | ER33 and [the Science 01 foam calculations](../../aera/research/science01/run/foam) |
| [ER142](ER142.json) | ER132–142 with cumulative registers | 363 | ER170 |
| [ER155](ER155.json) | ER132–155 with cumulative registers | 981 | ER170 |

The [restoration program](restore.py) reads UTF-8 recipes, validates each original inventory against a fixed SHA-256, reconstructs and checks all 1,414 files, then writes and reads back the bytes. When a name is unchanged, the program takes its bytes from the specified basis. The changes identify relocated public copies, literal text, or combinations of text and zero-based half-open line ranges. The opening index derives from the archived ER16 records. Historical references to restricted originals are provenance only. The recipes contain no transcripts or private input packages.

## Reproduce the earlier checks

Begin at the repository root in a clean checkout with Git LFS content and the [ER200 dependencies and prepared source files](../ER200_REPLAY.md). Use short paths. Prepare a new scratch directory outside the checkout. The command below creates it.

```sh
python -I -B -X utf8 framework/gravity-and-er-foam/history/restore.py --repo . --out ../er-history
```

The first register can now run independently. Its second check needs the frozen reader.

```sh
python -I -B -X utf8 ../er-history/AERA_r19_ER_20261227/verify.py
python -I -B -X utf8 ../er-history/AERA_r19_ER_20261227/checks/compare_reader.py framework/aera/reader/aera_r19_Private_Review.pdf
```

The ER142 and ER155 verifiers open earlier reports. Copy the twelve preceding ER directories through ER131 beside the restored checkpoints, preserving the original names. In PowerShell on Windows run

```powershell
Get-ChildItem -LiteralPath framework/gravity-and-er-foam -Directory | Where-Object {
    $_.Name -match '^AERA_r19_ER([0-9]+)_[0-9]+$' -and [int]$Matches[1] -le 131
} | ForEach-Object {
    Copy-Item -LiteralPath $_.FullName -Destination ../er-history -Recurse -ErrorAction Stop
}
$pins = '\\?\' + (Resolve-Path -LiteralPath '../er-pins').Path
python -I -B -X utf8 ../er-history/AERA_r19_ER142_20261229/verify.py --sources $pins --replay
python -I -B -X utf8 ../er-history/AERA_r19_ER155_20261229/verify.py --sources $pins --replay
```

On other platforms use the prepared source path directly. Each command replays that checkpoint's own finite calculations and checks the historical bindings. Use the separate ER200 run for the cumulative chain and later research.
