# Verification guide

The [preserved study](studies/33-inverse/README.md) contains its input table, five derivations and the exact checks. The [archive ledger](archives.csv) identifies the original ZIP and its internal directory prefix. The directory manifest covers each included file except itself.

From this directory in a combined checkout, run the integrity test, the full offline study, or the source check as appropriate. The third command requires a checkout or source folder containing all [34 inputs](studies/33-inverse/sources.csv) at their paths in the [pinned revision](https://github.com/xApologies/MK-ULTRA/tree/e8773796e4f7c1cd7d38c2bfd5de85ea5d0b6c93).

~~~sh
python -I -B -X utf8 verify.py
python -I -B -X utf8 verify.py --full
python -I -B -X utf8 verify.py --source /path/to/pinned/checkout
~~~

The wrapper checks the cumulative register, evidence paths and archived digest manifest. Source mode also checks the actual Git object IDs and SHA-256 digests, then runs the original study verifier. [Recorded results](studies/33-inverse/verification.txt) cover 108 site records, 17 transitions, the angular and metric calculations and 15 response windows. The calculations use Python and SymPy. Each prior directory retains its own requirements and source revision.

The older manuscript and r19 are fingerprinted in [the manuscript inventory](studies/33-inverse/manuscripts.csv). The supplied checklist matches the archived copy. No code run independently certifies the 35 physics claims. Native quantum gravity closure remains open.
