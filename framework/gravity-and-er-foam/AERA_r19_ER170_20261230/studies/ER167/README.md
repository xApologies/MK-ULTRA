# aera · ER167

Start with aera_ER167_B_Host_Update_and_PairGate.pdf or its editable counterpart ER167_decision.md. Each section of the Markdown corresponds to one report page.

In the Phase III seed representation a single ordered seed pair gives one Boolean comparison. The finer tile representation can retain differences. Its post-update site states, comparison orientations and actual permission at P1 remain unresolved. Terminal matching provides a conditional restriction on a single tracked carrier.

## Reproduce the checks

Extract the archive and run this command in ER167 with Python 3.11 or later, using the standard library with assertions enabled.

    python -I -B -X utf8 verify.py

Compare the output to results.txt. To check the manifest on a clean extraction using GNU tools, run

    sha256sum --check SHA256SUMS.txt

The optional first argument to verify.py is the root of a materialized xApologies/MK-ULTRA checkout at 075e32a6f5307dc493aa98c09cd217384c6545f4. It needs only the indexed paths. That mode compares all passages, complete files and three databases with the originals and prints one additional success line. The main offline mode checks the hash of each complete included source, the references and excerpt coverage. The archive manifest covers the excerpt file.

## What the checks establish

- verify.py reads the Closure, R62 and R47 databases in immutable mode and checks the declared scope of the records. It then runs test167.py.
- test167.py decodes the two diagonals from the original Phase III definitions, replays the registered R07 and R10 checks, verifies the fixed-chart involutions and uses the supplied R01 matrices. The gate tests enumerate Boolean assignments to argument keys. They do not choose a gate.
- The two Python modules in qmo are the pinned repository evaluators. The finite rotation checks use proper signed permutations and exact integer arithmetic. The marked-frame test supplies a diagnostic graph and retained decorations only. Test labels, normalized valuation and event records are artificial controls for the validator.
- The polynomial checks expand the flux, parity and ER161 formulas with independent variables. The proof of the bound on page 10 uses nonnegative terms. With x equal to either p or q′, let y be the other contrast and set Wcap = κr(1 − r)D. Then

    D − Wcap + X(x) = D[1 − κ(1 + r(1 − r))] + (1 − κr)x

    D − Wcap − X(x) = κ[(1 − r) + r²]D + y + κrx

  Both expressions are nonnegative under the stated inequalities. Also W ≤ Wcap. Thus W + |X(x)| ≤ D. This calculation does not require a value of κ. The code checks both signs and both contrasts as polynomial identities.
- Counts here describe finite control domains. No frequency, physical coefficient, direction, edge activation, update schedule or choice of carrier is inferred.

## Provenance

- ER167_sources.tsv maps each report page to the pinned repository paths, line ranges, file digests and links. ER167_passages.txt supplies the cited ranges for longer texts. records and qmo contain the other indexed originals in full. github_blobs.json and bundled.json record their identities and locations.
- sql_sources.tsv locates the included SQLite sources under data. frozen_r19_pages.tsv cross-references equation numbers in the frozen 3,516-page reader. audit_map.tsv states the limited roadmap scope.
The original companion ZIP retains the external input receipt. The local manifest covers this published copy.
- SHA256SUMS.txt covers every other file in the archive. The standalone PDF matches the archived PDF byte for byte.

The repository, frozen r19 and earlier notes remain unchanged.
