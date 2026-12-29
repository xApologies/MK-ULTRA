# aera · ER103 · From Genesis seeds to T2 routing

Vera with Astraeus for Genesis · 28 December 2026

Start with aera_ER103_Genesis_Routing.pdf. Pages 1–4 trace T1 into the primitive pair decision. Pages 5–7 test the effects of placement, Fusion and historical chirality flips. Pages 8–11 replay the archived two-hydrogen reconstruction and separate positive strength, net flow and identity. Pages 12–13 test what is lost when many sites are reduced to eight labels. Page 14 and ER103_decision.md give the decision and the next question.

## Offline replay

Use Python 3.11 or later with NumPy and SymPy installed. In this extracted directory run

```sh
sha256sum -c SHA256SUMS.txt
python -B -u verify.py
```

The reference run used Python 3.12.16, NumPy 2.3.5 and SymPy 1.14.0. Keep Python assertions enabled. Expect 91 PASS lines and a completion message. Compare results.txt for the full transcript. The last digits of floating-point diagnostics may depend on the platform. The exact bounds are checked separately. The suite reads only local files.

## Calculations

- seed.py checks the full-diagonal stack, the two pair collisions, square registrations, alternative seams, lifting of projected walks and the degree bound on small graphs. Its update(s, E, local, orientation_after, domain_after, gate) implements one simultaneous event. Supply the incoming state mapping s, the incoming ordered pairs E and a family local indexed by site. Each local function receives the old site state and its old neighbors keyed by occurrence. orientation_after(s, E, p) must give the relative embeddings for the supplied successor pairs using the updated states p. Supply the full comparison domain in domain_after and a Boolean gate. An omitted pair remains unevaluated. The function obstruction(rows) looks for incompatible decisions on identical complete inputs.
- affinity.py minimizes the positive-support errors separately within each endpoint block and checks all 256 flip patterns under the stated all-pairs hypothesis.
- parity.py verifies the candidate counts, the open-boundary argument, projection identities and a symbolic test of two uses of a fixed symmetric operator.
- replay.py reads the six files in archive/, reconstructs T0–T3, compares the 52 recorded values, checks directional flows and inventory bounds, and measures the effect of taking parity means between steps.
- interval.py treats the stored binary fields as exact values and the source settings as exact decimals. It uses rational arithmetic and integer square roots at 128 fractional bits to enclose the T2 strengths. It checks directional sums, signs through T3 and a simultaneous bound on the inventory needed for departures.
- verify.py checks the six input digests and runs the five calculations. The tests do not require an installation of the original repository.

## Provenance

ER103_sources.tsv indexes the 81 source links in the PDF at xApologies/MK-ULTRA revision 97b4b6cc9476ea427347312d66c4a4512e3d8772. Each digest covers a complete referenced file. For binary files the link identifies the whole file. The PDF and index were checked against the recovered snapshot.

archive.sha256 covers the six historical files. The two 32 × 32 × 32 field inputs were recovered from the concurrent reconstruction source inputs. The tile tensor, manifest, phase settings and recorded ledger come from the ER33 H2 source archive. The reconstruction specifies its grid and numerical settings. Those choices have no status as newly derived physical parameters.

inputs.sha256 identifies 16 separate provenance files by their paths in the originating workspace, including the frozen paper, three audits, ER97, the roadmap and ER98–102. They are unnecessary for replay. SHA256SUMS.txt covers the distributed files except itself. The paper and repository remain unchanged.
