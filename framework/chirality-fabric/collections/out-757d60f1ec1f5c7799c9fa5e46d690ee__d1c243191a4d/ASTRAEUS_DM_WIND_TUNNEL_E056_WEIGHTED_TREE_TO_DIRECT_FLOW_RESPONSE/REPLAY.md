# Replaying the E056 finite response test

The historical runner expects an H2 helper and two numerical input archives
beside the experiment. The repository preserves those inputs in other
collections. This additive replay uses their recorded contents directly.
The original runner and sealed outputs remain historical evidence.

Run from this directory with Python 3.11 or later and NumPy.

```
python -I -B -X utf8 REPLAY_E056.py --out NEW_DIRECTORY_OUTSIDE_THE_CHECKOUT
```

`REPLAY_BINDINGS.json` pins the H2 source text, the local E043 extension,
the E056 analysis and the numerical and source files. Numerical object
digests name the files under `framework/aera/sources/numerical/objects/`
with a `.npz` suffix. The expected output digests identify the historical
arrays for comparison. The replay checks the nine local input digests and
both numerical input digests before computing. It creates a new output
directory, writes the four CSV tables, two numerical archives and JSON
summary, and prints the summary on standard output.

The replay embeds the reviewed helper definitions before the original
`run_T`, then the E043 inherited-environment function and the E056 analysis
starting at `ENV_FIELDS`. A local function isolates the helper's numerical
`SRC` variable from the directory used by the analysis. No source file is
loaded as dynamic code. These are the reconstructed sandbox definitions.

Compare parsed data and numerical arrays, retaining floating-point differences.
A clean replay with NumPy 2.5.5 preserved the categorical result
`CLOSED_MODERATE`. The maximum absolute differences from the archived
numbers were below 1.2e-16 on the orbit, 5.6e-9 on the fitted tree matrix
and 5.6e-12 in the reported scalar summaries. These are observed differences
on one system. They do not establish byte identity or a universal tolerance.
The experiment addresses the tested response in the fixed finite model only.
It establishes no external detection or new physical identification.
