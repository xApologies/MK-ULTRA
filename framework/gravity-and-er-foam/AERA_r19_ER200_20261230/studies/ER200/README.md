# aera · ER200 · The next ordered values

30 December 2026 · Frozen r19 · Roadmap task 1 · Following ER199

[Report](aera_ER200_The_Next_Ordered_Values.pdf) · [Editable text](ER200_decision.md) · [Proofs](ER200_derivations.md) · [Replay log](results.txt)

Frozen r19 supplies a conditional relation between a proposed event and its possible next outcomes. The local preselection read and both dynamic B witness chains remain unproved. ER200 tests information loss from pooling, joint recovery of signed amounts under restricted access, the limits of midpoint data and one possible parent-to-local comparison.

This package is a self-contained ER200 supplement. Frozen r19, the source repository and the local organization of the project are unchanged.

## Replay

Extract the ZIP. Inside ER200 use Python 3.11 or later with standard SQLite.

    python -I -B -X utf8 verify.py

Offline replay uses bundled data. No earlier archive, network service or third-party Python library is required. An optional source comparison checks the 30 indexed source files and 14 database inputs against an original-line-ending checkout of the [pinned repository](https://github.com/xApologies/MK-ULTRA/tree/075e32a6f5307dc493aa98c09cd217384c6545f4).

    python -I -B -X utf8 verify.py /path/to/MK-ULTRA

For a separate integrity check with GNU coreutils use

    sha256sum --check --quiet SHA256SUMS.txt

## Evidence and checks

- ER200_sources.tsv gives the exact repository path, line range, hash and link for each source in the report. ER200_passages.txt collects excerpts. The qmo and records folders contain complete selected originals. bundled.json and github_blobs.json provide the corresponding mapping and identifiers.
- The frozen PDF page index extends ER199. The principal equations were checked against the paper itself. The external receipt in the original local check ZIP records external project inputs verified at build time, including the attachment, prior reports, three audits and roadmap. Those inputs are separate from the self-contained verification data. audit_map.tsv records the present scope.
- sql_sources.tsv identifies the 14 read-only QMO inputs in data. The earlier @genesis transcript is checked against the bundled registry and runtime syntax without executing that reference runtime.
- test199.py, inherited.py and their data preserve the earlier four-slot comparison and the restricted capacity bounds. The R16 and R17 numerical conditions are explicitly conditional. R34 limits their physical interpretation.
- test200.py regenerates every new result table for comparison. pooling.tsv records the exact effect of merging alternatives. cuts.tsv and cut_example.tsv record the order test. matching.tsv and assignments.tsv give the five-row example and all surviving assignments. interval_swaps.tsv compares the uniqueness proof with directed cycles. midpoint.tsv records the stable unlabelled branching control. joint.tsv tests simultaneous witness compatibility.
- In the numerical tables all slot amounts use integer numerators in seventh parts. Positive X and Y in cut_example.tsv denote transfer from s and t respectively. Page 8 lists the signed changes in the observed A coordinates, so its signs are the opposite of those transfer directions.
- The replay tests the implications of declared hypotheses. It supplies no native generator assignment, access policy, selection law or identity maps for P1.
