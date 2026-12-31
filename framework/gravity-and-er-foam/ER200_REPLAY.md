# Replaying the ER200 calculations with the current QMO

The [study checkpoint](AERA_r19_ER200_20261230/CHECKPOINT.md) and [source ledger](AERA_r19_ER200_20261230/PROVENANCE.md) retain their original scope. The [QMO restoration](../../provenance/publication/qmo_restoration.json) changed four paths that older studies compare byte for byte. Running the historical `--sources` check against the active tree directly can therefore fail even in a complete checkout.

## Prepare the original source inputs

Start at the root of a checkout with its Git LFS payloads present. Use Python 3.11 or newer with PyMuPDF, NumPy, SciPy and SymPy. Use a new temporary folder outside the checkout. On Windows use short absolute paths and long-path support.

```sh
python -I -B -X utf8 framework/gravity-and-er-foam/prepare_er200_sources.py --repo . --out ../er-pins
python -I -B -X utf8 framework/gravity-and-er-foam/AERA_r19_ER200_20261230/verify.py --sources ../er-pins --replay --reader framework/aera/reader/aera_r19_Private_Review.pdf
```

On Windows the second command needs the absolute extended path to the input directory for deeply nested source names. For example, in PowerShell after the first command run

```powershell
$pins = '\\?\' + (Resolve-Path -LiteralPath '../er-pins').Path
python -I -B -X utf8 framework/gravity-and-er-foam/AERA_r19_ER200_20261230/verify.py --sources $pins --replay --reader framework/aera/reader/aera_r19_Private_Review.pdf
```

The [preparation script](prepare_er200_sources.py) checks the five study inventories for ER97–200 and combines their 763 rows with the database and numerical-array references. The union has 470 distinct paths. Every output must match the original size and SHA-256. The command prints the active and historical digests of every reconstructed input. An unknown mismatch stops the command. Preparation does not execute any study or modify the registry.

The reconstruction targets the [ER200 publication](https://github.com/xApologies/MK-ULTRA/commit/0d67fad8e0a94ae091d23935a94f77f383888861). The canonical text and edge shard 150 retain their original prefixes. In the scratch copy of object shard 077, the last record omits the two appended references to canonical line 66570 and edge 75464. In the scratch copy of the native guide, the original closing paragraph follows the first eight lines. The active [graph](../aera/native/README.md) retains all new relationships. The temporary files serve only as historical study inputs.

## Strict numerical comparison on Windows

ER174–176 use exact comparisons of floating-point results. Stock evaluations of array logarithms and exponentials on Windows can differ at the last bit. On the tested machine this changes an early-cycle diagnostic and one drift count. Retain failures from the stock run separately.

A [separate profile](windows-fp/replay_windows.py) reproduces the earlier Windows arithmetic check in a disposable environment. It requires Windows x64 with AVX2 and FMA3, Python 3.11 or newer, NumPy 2.3.5, SciPy 1.17.0, SymPy, PyMuPDF and the Zig 0.14.1 compiler. Start from a stock environment. Supply the installed compiler and a fresh scratch directory. Use a checkout with all 15 ER snapshots unchanged and without generated files.

```powershell
python -I -B -X utf8 framework/gravity-and-er-foam/windows-fp/replay_windows.py --repo . --scratch ../er-fp --zig (Get-Command zig).Source --full
```

The script verifies the 15 snapshot inventories before compiling the included source. It creates an isolated child environment and leaves the caller's Python installation unchanged. Omit `--full` to run the arithmetic probes and three auxiliary comparisons alone. With `--full`, the driver additionally prepares its own historical sources and runs the cumulative verifier with the SHA-256-pinned r19 reader. Inspect `arithmetic.json`, `ER174.txt`, `ER175.txt` and `ER176.txt` in the new folder. A full run also records `sources.json` and `full.txt`.

[The evaluator](windows-fp/portable.py) routes only supported finite binary64 arrays through [the arithmetic implementation](windows-fp/vectors.c) and its [constant tables](windows-fp/tables.h). Other cases retain the original NumPy calls. The code uses high-accuracy vector polynomials with fused multiply-add operations and a reciprocal rounded to five fractional bits. These are arithmetic implementation details. No study coefficients, fixtures or comparison thresholds change. The numerical source derives from NumPy 2.3.5, source distribution SHA-256 `784db1dcdab56bf0517743e746dfb0f885fc68d948aba86eeec2cba234bdf1c0`. The [redistribution notice](windows-fp/LICENSE.txt) applies. Only source is distributed here.

The [sampled arithmetic check](windows-fp/precision.py) compares 424 recorded values exactly and checks selected inputs against high-precision decimal evaluations. Agreement on those inputs does not identify the original processor, bound general error or establish a physical claim. Earlier ER86 and ER87 printed values can remain platform dependent. Keep the [ER120 source qualifications](AERA_r19_ER120_20261229/PROVENANCE.md), including the ER97 input digest cited by ER98. Independent replay of the calculations cannot authenticate a missing PDF.
