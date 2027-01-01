# Reproducing studies 19–28

Run from the directory containing this file. The default command uses the Python standard library. The full and checkout runs also use NumPy and SymPy. The recorded runs used CPython 3.12.16, NumPy 2.3.5, SymPy 1.14.0 and mpmath 1.3.0. Use the active environment’s Python executable, with assertions enabled.

```sh
python -I -B -X utf8 verify.py
python -I -B -X utf8 verify.py --full --jobs 4
```

The first command checks the preserved study folders. The second executes all 67 original `check_*.py` programs, each in a fresh process in its own directory. It repeats the inventory after execution. Use `--jobs 1` to run the studies sequentially. Neither command requires a checkout or network access. The summary is in [verification.txt](verification.txt).

## What the checks establish

- [archives.csv](archives.csv) maps the ten original ZIP names and SHA-256 digests to the expanded folders and records the digest of each original manifest. The ZIP digests identify the inputs for comparison with the original downloads. The verifier works from the 253 expanded files, including all ten PDF reports and the ten original manifests.
- The verifier checks every manifest against the register, then every listed member against its own manifest. It also checks file counts, expanded sizes and the source references. Six copies of `all_steps.csv` match byte for byte, as do nine copies of `joint_history.csv`. Each table contains 108 data rows. These are reused records, so their repetition adds no independent observations.
- [pinned-sources.csv](pinned-sources.csv) consolidates 114 references into 44 distinct repository paths, with the SHA-256 digest, Git blob ID, revision URL and citing studies for each. Each study’s own `sources.csv` retains the original context.

## Optional check against MK-ULTRA

Pass a trusted local directory containing the 44 paths from [the pinned revision](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14). Preserve the source bytes, including line endings. The directory can be a separate checkout or a subset with the same paths. Replace the example path below with that directory.

```sh
python -I -B -X utf8 replay.py "/path/to/MK-ULTRA"
```

The runner verifies the 44 SHA-256 digests and Git blob IDs before and after running the ten documented checkout commands. It uses the supplied files, including executable research code, without fetching or switching revisions. The recorded run used a local subset. This checks file identities and the named controls, with no assumption about the current branch or the rest of a checkout. See [source-replay.txt](source-replay.txt).

| Studies | Checkout coverage |
| --- | --- |
| 19 | File identities only. The study’s eleven mathematical checks run under `--full`. |
| 20–22 | Fixed-frame QMO, H2 exposure, provenance and selection controls, including preserved receipts |
| 23–25 | Per-study source audits |
| 26 | Source audit and orientation retention control |
| 27–28 | Source audits plus frame, selection, H2 and neighbor controls |

A passing replay confirms the recorded tests under each study’s assumptions. It leaves physical bridge strength, generic orientation sufficiency and indefinite nonlinear stability open. No coefficient has been fitted or added by these runners.

## Diagnosing a failure

Check the first failing relative path or command. For a digest mismatch, compare the exact bytes with the appropriate archive or pinned source, including line endings. Preserve the diagnostic before attempting a repair. Replacing a manifest with freshly calculated hashes would hide the discrepancy. For a failed computation, rerun that program in its own folder with the same interpreter flags, adding the checkout path only if its README specifies one.
