# aera · ER98 · Drive from History

Vera with Astraeus for Genesis · 28 December 2026

Open the ER98 report first. The roadmap follows the result. The roadmap is [at the snapshot root](../../ROADMAP.pdf). The package runs offline once Python and SymPy are installed.

## Reproduce the algebra

From the extracted ER98 directory, use Python 3.10 or later with SymPy. The recorded environment used Python 3.12.16 and SymPy 1.14.0.

```sh
python -B -u verify.py
```

The command includes relaxation_check.py in a separate process. A mismatch raises an exception. The recorded output is results.txt. There are 24 primary and 15 supplementary checks, followed by one overall status line. To verify the archive contents on systems with sha256sum, run `sha256sum -c SHA256SUMS.txt` before editing.

## What is checked

- The two beads each have a nine-site ring, three spokes and a triangular core. Three permanent contacts point from B to A. The optional switch is absent. Incidence is positive at the tail and negative at the head. The two contact coordinates use columns (−1,1,0) and (−1,0,1).
- The finite-step test retains all 33 edges with distinct symbolic factors per step. It checks the forward current and balance restriction, including the determinant giving two directions. Imposing a common input level gives zero.
- The relaxation test eliminates the two bead interiors, retains the two contact offsets until cancellation and checks the arc determinant. The historical ER93 unit graph is an exact regression case. In this case the calculation covers all 22 independent internal contrasts and compares the port reduction with a separate full graph solve.
- The fixed graph also checks a steady response to all edge forces, the separation of eight internal cycles and two measured directions, reversal of orientations and the rejection of gradients. A reduced Laplacian inverse uses a coordinate reference for solving differences. No physical contact is grounded.
- The code checks the averaging identity, endpoint flip parity and cancellation of two saturated exchanges. The theorem for arbitrary finite sitewise returns is proved in the report. No finite numerical run proves that theorem.

The illustrative unit graph specifies a resistance calculation. It is not a choice of physical rates for the simultaneous averaging process. Large unit steps on a high-degree graph would generally violate its row bound.

## Scope and provenance

ER98_sources.tsv contains 53 source links. roadmap/Roadmap_sources.tsv contains 67. The repository snapshot is xApologies/MK-ULTRA at 97b4b6cc9476ea427347312d66c4a4512e3d8772. The review inputs are separate from that snapshot. inputs.sha256 identifies the exact local inputs, which are not bundled. The reports refer to PDF page numbers. Audit 1 is the three-page assessment, Audit 2 the four-page expanded assessment, and Audit 3 the two-page focused assessment, all dated 26 December 2026.

The check suite uses no observed value or desired metric output. It establishes identities and conditional graph results. It supplies no native selection of the graph, incoming site profile, clock, independent force or coefficient. It also makes no identification of signed transfer with a spacetime covector. The one mixed ER entry h from ER97 remains open.

Use roadmap/ER99_decision.md to guide the next investigation. It records no new ER99 outcome. The frozen paper, the three reviews and the repository have not been edited.
