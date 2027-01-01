# Reproduce the research record

The [four archive identities](archives.csv) bind each new study to its original ZIP digest and member count. The studies contain 89 files, including four reports, inputs, proofs, executable checks, source maps and their individual integrity manifests. The study directories are byte-preserved. [The combined source table](pinned-sources.csv) reduces 83 references to 37 distinct files at [0ec86bfbeb1f](https://github.com/xApologies/MK-ULTRA/tree/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc). Each Git blob identifier was checked at that revision. The earlier [00–18](../er-history-20270101/VERIFICATION.md) and [19–28](../er-continuation-20270101/VERIFICATION.md) guides retain their own source revision.

From this directory in the combined checkout or extracted package, use Python 3.12 with assertions enabled. These commands check integrity, run the four study verifiers offline and run their source-dependent controls, respectively. The source argument may point to a separate checkout or a directory with the same 37 files at their repository paths. Source replay was tested with NumPy 2.3.5.

~~~sh
python -I -B -X utf8 verify.py
python -I -B -X utf8 verify.py --full
python -I -B -X utf8 verify.py --source /path/to/pinned/checkout
~~~

The directory verifier checks study manifests, digest agreement across sources, the 41 entries in the new register, all 178 inherited entries and the existence of every evidence and report target. The offline mode calls the four study verifiers so that tests without a standard filename prefix are included. The source mode also exercises the selected historical H2 functions and QMO modules. It needs no site selection or new activation rates. [Source replay output](source-replay.txt) and [offline results](verification.txt) are provided.

For the full earlier sequence, run the two commands in each earlier directory as listed below. Earlier programs also used SymPy 1.14.0 and mpmath 1.3.0.

| Directory | Check the files | Replay the offline calculations |
| --- | --- | --- |
| er-history-20270101 | `python -I -B -X utf8 verify.py` | `python -I -B -X utf8 replay.py` |
| er-continuation-20270101 | `python -I -B -X utf8 verify.py` | `python -I -B -X utf8 verify.py --full --jobs 4` |

The historical tests cover 116 and 67 program runs respectively. Verification establishes file integrity and reproducibility on the stated inputs. The physical assumptions and unresolved questions are documented in the studies.
