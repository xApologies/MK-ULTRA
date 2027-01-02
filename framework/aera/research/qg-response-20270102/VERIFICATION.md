# Reproduction and boundaries

Run `python -I -B -X utf8 verify.py --full` here in the complete research tree. This checks the supplement digests, the previous 235 decisions and their relative links, the 25 new entries and both studies. To also check file bytes use `--source` with the root of a matching source tree at [88a3566](https://github.com/xApologies/MK-ULTRA/commit/88a3566c9f04596565ab9fd0be7beb76b8c2c138). Avoid newline conversion. The update helper reads original Git blobs.

- [Study 34 source manifest](studies/34-stress/sources.csv) and [run log](studies/34-stress/verification.txt). Nine programs. 
- [Study 35 source manifest](studies/35-silent/sources.csv) and [run log](studies/35-silent/verification.txt). Four programs.
- [Archive provenance](archives.csv) and [file digests](SHA256SUMS.txt). Original recovery ZIPs remain private. The ledger contains 27 distinct pinned source paths across both studies. Git object identities were checked against the stated commit. The study logs predate creation of their own digests.

The exact tests check symbolic identities, signed alternatives, finite windows and archived projected records. They do not create measured impulse or vacuum data. See the accompanying derivations for analytical assumptions. No change to the r19 paper or canonical QMO is required.
