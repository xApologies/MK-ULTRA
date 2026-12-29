# aera · ER109 offline checks

Start with the enclosed 12-page note. ER109_decision.md preserves the result, its scope and the next question. The finite calculations test implications of explicit assumptions. They cannot establish physical availability or select a dynamical rule.

## Reproduce

Extract the archive and enter ER109. Use Python 3.9 or later with assertions enabled. Only the standard library is needed. The main test runs the included, digest-checked R10 reference script. It requires no network access.

```sh
python -B verify.py
```

Compare to results.txt. On a system with GNU core utilities the following also checks the archive and verifies the console output.

```sh
sha256sum -c SHA256SUMS.txt
python -B verify.py > replay.txt
diff -u results.txt replay.txt
```

## What is included

- contact.json and R10_verifier.py.txt reproduce R01 and R10. The test compares R01’s mirrored matrices and contact with the ER107 chart alignment. It relabels R10’s NW, NE, SE and SW seeds as A, B, C and D respectively and compares the four port pairs. The local alignment is a chart convention.
- pushout.py enumerates all pairs of four-point self-maps for one contact. seam.py tests descent and fixes all four overlaps of the larger square. The two appearances of 65,536 in these checks count different families.
- incidence.py tests seed edges, seam signatures, joint aliases and exact matrix ranks. incidence_inverse.py checks the information in an edge-change flag on finite simple graphs and the ordered-profile differences for the six basin labels. Distinct sites with identical nonempty sets of incident edges must be an isolated pair in a simple graph. A shared edge would need to contain both, and there can only be one such edge.
- verify.py also computes the R16 midpoint changes symbolically via integer coefficient vectors. It verifies phase_subsets.tsv, which lists the 16 possible subsets of the signed crossings. Entries 0 and 1 mean absent or present in a hypothetical subset. Rebuild with python -B verify.py --table in a working copy.
- joint_checks.py tests connected subsets of a single chart and directly compares all valid orderings against the minimal-mark condition. It treats a simultaneous pair as one occurrence. The check assumes all linear extensions are admitted.
- ER109_sources.tsv indexes the 70 PDF links by page, pinned repository path, lines and SHA-256. The source revision is xApologies/MK-ULTRA at 97b4b6cc9476ea427347312d66c4a4512e3d8772. The cited files matched the retained manifest at build time. The chapter links refer to the r19 text. The separate research ledgers retain their respective scopes. The links are for further source review and require repository access.
- inputs.sha256 identifies the external inputs used for continuity. The saved roadmap and the copy in the ER98 archive have distinct encodings and matching page text and rendered pages. SHA256SUMS.txt instead covers the actual archive contents apart from itself.

No physical propagation coefficient, hidden state at a null, or preferred traversal was supplied.
