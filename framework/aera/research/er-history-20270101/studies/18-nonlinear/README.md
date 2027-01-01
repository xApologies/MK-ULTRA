# aera • Nonlinear ER stability and the circulating Helicon

1 January 2027 • Research supplement by Vera and Astraeus for Genesis

Start with the [nine-page research note](aera_ER_Nonlinear_Stability.pdf). The question is whether the reference limit of two has a native meaning, and whether the feedback keeps a slightly disturbed wave close indefinitely. P1 stays paused. No changes were made to frozen r19, the ER200 conditional metric reconstruction, the repository or the prior History.

## Findings

The two-slice field quadratic equals twice the modal energy when summed over the reference wave. The exact nonlinear evolution has a residual term. No global site cutoff of two holds for every nearby D2 continuation. Preservation of suitable signed bridges bounds the field. This is conditional. Certain D2 parameter choices provably fail nonlinear stability, and others allow long but finite stable evolution. Native admission, the stabilized branch and an all-time trapping argument remain open.

| Question | Derivation |
|---|---|
| How does signed momentum feed the next cut? | [Exact residual and phase-weighted sums](recursion.md) |
| What happens to energy and the bound? | [Bridge terms, signed defect, all-time condition and escape](energy.md) |
| Why is native Persistence a distinct question? | [Gap obstruction, full-state test and conditional stability](persistence.md) |
| Which branch is ruled out? | [Instability below and at the threshold, indistinguishable normalized orbits](instability.md) |
| What would identify the branch? | [One relative bridge change and three field updates](replay.md) |
| Is the region of oscillatory modes nonempty? | [Full six-site spectrum and frequency certificate](frequencies.md) |
| Does control survive the nonlinear terms? | [Explicit finite-time bound with winding and current estimates](normal_form.md) |

## How to use the result

1. Preserve a shared site frame, the originating states and their signed memory. A six-step scalar return, an eighteen-step linked projection and an identity return on a full native History are separate tests.
2. Check the D2 equations on actual amplitudes if available. Alternatively the replay in the fifth note can identify the two dimensionless parameters when the change is admissible and an independently computed response is available. A fit to the normalized field alone cannot select a branch.
3. Apply the instability test first. If it clears, check the roots and the frequency inequalities before applying any duration bound. The measure result supplies no lower bound for an unknown parameter pair. The one-twelfth endpoint of a mathematical estimate in the seventh note carries no identification with the earlier continuity transfer fraction.
4. For a native stability claim, evaluate the five-factor profile on a genuinely admitted return chart. Check the gap, the strict minimum and the retained directions. For full D2 the return preserves volume, which would also force exact conservation of that local certificate.

## Scope and evidence

The physical equations and definitions are indexed by [file, line range, checksum and pinned repository URL](sources.csv) at MK-ULTRA revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14. GR QMO canonical lines 63307–63319 classify the local-edge D2 dynamics as exploratory. The D2 results here retain nonlinear feedback in both equations, on a fixed allowed graph. The stability calculation uses identical inertias and quartic coefficients, no drive, a zero uniform velocity, the sign-reversing six-site solution and its unrestricted perturbations after removal of the mean. This is a comparison with the native program. It establishes neither a microscopic law for changing topology nor the gravitational polarization sector.

The [108 site observations](input/joint_history.csv) are byte-identical to source/joint_history.csv of the earlier aera_D4_Witness.zip. They supply normalized fields and high/low labels. The amplitude ratio, force coefficients, individual signs for nearby histories and their native Persistence profiles are not recorded in that table. Perturbations are alternative initial data. Auxiliary inequalities, algebraic evaluation points and tests of the method introduce no fitted physical coefficients. The external mathematical theorem used only to sharpen the duration estimate is identified and linked in the frequency note. It supplies no ER dynamics.

## Reproduce the finite checks

Extract the complete archive and run the following from its root with Python and SymPy installed. The checks were run with Python 3.12.16 and SymPy 1.14.0.

```sh
python3 -I -B verify.py
```

The verifier checks SHA256SUMS.txt and runs seven offline programs. [The recorded output](verification.txt) excludes the manifest line because it was generated before the manifest. The programs verify the saved record and the symbolic identities used by the analysis. The analytic arguments in the notes require mathematical review and go beyond what those programs check. No finite run is used to certify an infinite trajectory.
