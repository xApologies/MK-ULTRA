# aera · Three ER questions

1 January 2027 · [Research report](aera_ER_Three_Cases.pdf) · [Decisions and next tests](open_questions.csv)

**Scope.** This continuation uses the frozen r19 and GR QMO sources in MK-ULTRA, the prior mathematical checkpoints and exactly the same constructed finite History. P1 remains suspended. The conditional ER200 metric reconstruction is unchanged. Nothing was committed to the repository. No response coefficient was selected or fitted. Conclusions about D2 are mathematical statements about the exploratory dynamics on a fixed allowed edge set. They are not observations of particle behavior or proof of quantum gravity.

## What changed

| Case | Result and its boundary |
|---|---|
| Orientation alone | One shared rigid rotation cannot supply the required variation for the specified recurrent family under a regular response. With a known reference phase, known law and positive branch away from the threshold, five successive arrays of relative temporal phase cosines suffice locally. Four leave two next strengths free. This is evidence for the information carried by **ordered** angular data. The physical orientation map remains open. |
| Order into strength | For generic fixed laws there exist exact D2 histories with the same 22 cosine values on one bridge, the same five most recent values in order, equal current strengths and equal latest two field arrays. The next strength can differ. Thus order can encode the predecessor. Proving native use requires an independent evaluation. In the historical simultaneous rule the direct phase substitution misses by at least 1/48 in normalized site content. In the ordered full-gap test, identifying the firing angle with the comparison phase can instead eliminate all nearby variation. |
| Indefinite nonlinear stability | General Lyapunov stability over the simple elliptic D2 parameter region is false. A certified internal resonance curve admits arbitrarily small departures from initial data that later leave a fixed small neighborhood. The unperturbed solution stays on its orbit. Unbounded growth, native admissibility and stability at the as yet unidentified physical parameters are separate questions. |

## Reading order

1. [Five full angle arrays](inverse/five.md) gives the chronological phase, a local inverse of historical affinity even with unknown binary chirality, the simultaneous transfer error, two exact determinants, the sharp four-array obstruction and an all-time stability test.
2. [One edge and matched histories](inverse/order.md) proves the generic 22- and 24-reading results and constructs a permutation test with a required signed native contrast.
3. [Firing contacts](inverse/strong.md) checks six rounds with weak readings removed. It separates what a record can encode from what the full-gap exchange would allow it to encode.
4. [Physical directions](angle/orientation.md) treats the screened curvature, physical turning and single-trajectory dimension bound under the prior torus hypotheses.
5. [Persistence and actual activation](native/persistence.md) gives the five-factor comparison, clipped rate inequalities, required variation and joint lower bound on varying depth shares.
6. [Nonlinear resonance](stability/resonance.md) constructs the two modes and proves escape from a neighborhood without a drive. It includes the assumptions and an exact interval certificate. Its field coordinate uses the identity kinetic metric, so it equals $\sqrt{3C}$ times the field coordinate in the angular notes. The notation s there indicates parity. In the angular inverse $s=x^3y$.

## How the cases fit together

The angle history can contain the missing information even when an instantaneous rotation is insufficient. The decoder is a mathematical inverse. It has no assigned role in the native update. The active-contact rank test also applies on a segment of the resonance curve. Consequently the unstable perturbations there cannot remain invisible in all strong relative phase readings. Requiring the full reference exchange in every round would remove those perturbations from the allowed data. It would likewise remove the nearby variations needed for the return investigation. Restricting admissibility and proving stability under perturbations are different tasks.

The previous all-time trajectories on smooth compact nonresonant invariant tori are **assumptions** of the single-trajectory tests here. Their existence is not proved anew. The angle determinants and resonance counterexample require no such tori. The rational section $x=49/50$ and the narrow rational bracket for y isolate an existence example in the original dimensionless family. Neither number is assigned to the saved wave. The prime and nonphysical evaluations in the polynomial checks serve only to disprove zero identities. No finite simulation is used to infer indefinite behavior.

## First decisive native comparison

Record an actual eligible varying corridor in both directions. Protect the retained internal weights in the fixed-object sector. Bind the physical incidence and the available ordered ancestry across re-resolution. Compare the actual mismatch before admission, immediately before firing and after closure in the same transported frame. Keep each sign product, incoming gap, transferred amount, activation, opening and closing rates, neighbor term, threshold and base with its acquisition time. Check whether the transition really transfers the whole gap. Compute the rates before looking at the next effective weight. Compare to the withheld value and test the order contrast with other causes controlled.

Separately, establish or reject admission of the perturbation whose signs reverse across opposite sites. Opposite-site equality excludes this particular instability. It does not prove general stability. Test the exact resonance and projections at independently identified ratios before applying any parameter-specific conclusion.

## Reproduction

Use the extracted root with Python 3.12.16, SymPy 1.14.0 and NumPy 2.3.5 as tested. Keep assertions enabled.

~~~sh
python -I -B verify.py
python -I -B audit_sources.py /path/to/MK-ULTRA
~~~

The first command checks package digests and runs six offline mathematical programs. The [log](verification.txt) was captured before hashing. The second, optional command verifies five [pinned source files](sources.csv) against a local checkout. It makes no changes. The algebra checks complement the analytic arguments. No script is a native activation implementation.

The [field ledger](input/joint_history.csv) matches the same file in the prior bridge-energy archive. The 18 times yield 17 angle arrays and 13 complete five-array windows. All 102 adjacent cosines equal $-1/2$. The record cannot select the law, supply a single-edge 22-reading sample or establish that a native signal changes. Consecutive time windows never wrap around its endpoints.

### Prior research provenance

| Earlier checkpoint | Input used | SHA-256 of prior archive |
|---|---|---|
| aera_ER_Bridge_Energy.zip | Finite ledger, gap phase and matched strong visits | ae67b545851e3ffa4b8dee1d355dfdd04e073deb1505ea7430fe04035a093d7f |
| aera_ER_Return.zip | D2 coordinates, generic torus assumptions and mode witness | 851ff8b3878b2e7ece03956d040318590c5b8967849b40c97bc390548fddacaf |
| aera_ER_Activation_History.zip | Earlier two-chain comparison | dcc5229a346ea72be03171ebfcd9bfa79c31340ae5278c70efdabb496330b9c6 |
| aera_ER_Nonlinear_Stability.zip | Threshold and oscillatory spectrum comparison | c0bd00482edd1e224b23d03e9f2b35ad3c1402f791ec6c52e2ae64128ecd6918 |
