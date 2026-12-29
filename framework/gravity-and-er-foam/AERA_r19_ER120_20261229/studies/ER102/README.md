# aera · ER102 · The addresses of a Genesis mote

Vera with Astraeus for Genesis · 28 December 2026

Begin with the 15-page PDF. Pages 1–5 distinguish the native occupancy address, the local recursive argument and the two operator domains. Pages 6–7 test which data distinguish the positions. Pages 8–11 examine what the two chirality profiles can resolve. Pages 12–14 give a conditional operator test and follow the address through History. Page 15 and ER102_decision.md state the result and the next question.

## Replay

Use Python 3.10 or later with SymPy installed. From this extracted directory run

```sh
sha256sum -c SHA256SUMS.txt
python -B -u verify.py
```

Tested offline with Python 3.12.16 and SymPy 1.14.0. Compare the 72 PASS lines and class counts with results.txt. The calculations test identities and finite comparisons under the report's explicit hypotheses. They do not establish that a hypothetical operator, input or graph occurs in the physical update.

## Calculations

- address.py enumerates all 40,320 labelings and checks the transport and seed examples. The function registrations(edges, load=None, layer=None, anchors=None) yields induced full-cube assignments to vertices numbered 0 through 7. Label integers are binary xyz in that order. Optional load uses the occupied-000 convention. Anchors map label integers to known target vertices.
- pairgate.py tests the 4,140 partitions of the positions and the symmetric gates on layer and occupancy, for both handedness choices.
- seed_lift.py tests the parity profiles, degree and leakage formulas, the link supports and the creation profile. It checks all 4,096 subsets of the twelve one-bit links.
- dynamics.py checks the full product range, the four connected examples, ordered updates, normalized transitions and alternating supports.
- probes.py checks the symbolic recovery and path formulas. The function audit(responses) accepts four exact eight-entry outputs of one operator applied to x, y, z and even-parity occupancy, in that order. It returns row excesses and directed candidates for one-bit strengths. Check the closed common domain, fixed controls, admissibility, normalization, symmetry and nonnegativity independently. Verify zero row excesses, equal reverse strengths and signs before using the candidates. No numerical threshold is supplied.

## Sources

ER102_sources.tsv indexes the 80 citations linked to xApologies/MK-ULTRA at revision 97b4b6cc9476ea427347312d66c4a4512e3d8772. Each row gives the digest of the complete referenced file. The index and PDF links were checked against the recovered snapshot. The full sources are separate from the replay.

For an optional registry check, run the following command against that snapshot and compare the output with registry.txt.

```sh
python -B registry.py /path/to/framework/aera/native
```

The scan counts 2,397 handles and 74,191 active edges and checks the incident records for six handles. Registry connections alone cannot supply the missing equations.

inputs.sha256 identifies the original paper, audits, ER97 thread archive, roadmap and prior ER98–101 reports and checks. These paths refer to the originating workspace. SHA256SUMS.txt covers all files distributed here except itself. Frozen r19 and the repository were left unchanged.
