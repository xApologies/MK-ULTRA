# aera · Energy in a changing ER bridge

Research checkpoint · 1 January 2027 · [Reader’s report](aera_ER_Bridge_Energy.pdf) · [Three open questions](open_questions.csv)

The exploratory D1 action assigns motion and restoring energy to a bridge. The interaction depends on the bridge and the fields at both ends. D2 gives the interaction force and lets us calculate its signed work. We can also compute the wave balance as weights change. These two work calculations answer different questions. Their difference has an exact finite-step accounting. No physical energy unit, new response coefficient, independent energy reservoir or universal conservation law follows.

**Most useful result.** On the same bridge, the two strong visits have equal wave current, equal signed field gap and equal value of the earlier discrete bridge comparison. The incoming motion differs. Interaction work changes sign, and only the second visit precedes weakening. Work from changing weights in the wave balance is zero throughout this reference. The ordered local state distinguishes what a single total loses. Native ER access and use remain open.

This is an incremental research record. P1 remains on hold. The frozen r19 baseline, conditional ER200 metric reconstruction and repository are unchanged. No new restart was used.

## Evidence map

| Question | What to read |
|---|---|
| Where is the energy? | [D1 terms, two D2 balances and a residual](balance/balance.md). Includes the obstruction for a storage depending on three bridge slices and the exact relative History sum. |
| What does the same bridge do? | [Three visits and the phase test](case/direction.md) with [96 interior observations](case/visits.csv). The amplitude ratio remains symbolic. |
| Which earlier readings suffice? | [Local inverse and limiting sensitivity](readout/work_readout.md), [exact calculator](readout/local_predict.py) and [28 finite comparisons](readout/check_archive.py). |
| Does native activation read them? | [Protected geometry, Persistence, directional density and the missing inputs](native/energy_read.md). Includes two matched examples and a way to resolve the alternating ambiguity. |
| Does exchange accumulate? | [Bounded signed work on each bridge](stability/edge_work.md) and [the minimum admissible Persistence difference](stability/gap.md). |
| What still needs testing? | [Three unresolved cases](open_questions.csv) and the protocol below. |

## Conventions and assumptions

The comparison takes a fixed set of possible links, unforced D2 updates and consecutive signed states. For the six-cycle calculations use the homogeneous positive branch with the uniform field and drift removed. Denote the field and amplitude by $H=hX$ and $r=uR$, where $h,u>0$. Set $W=r^2$, $K=c_A^2 W$, $0<x<1$, $c_A^2u^2=1/3$, $y=\nu u^2/I>0$, $A=2+\nu r_*^2/I=2/x+yx^2$ and $C=c_A^2h^2/I=(A-y-1-x)/9>0$. These relations follow by substitution of the reference. They select no numerical x or y. Work in the balance and case notes is unscaled. In the local inverse and the long-time calculation it is divided by $h^2$. The symbol W in the long-time note denotes scaled graph work. There $K$ is the weighted coefficient. Mechanical work $P_n$ is separate from Persistence and from the recurrence polynomial used in the inverse.

The reference and its constructed ledger differ from nearby nonperiodic trajectories. The indefinite results assume the compact smooth invariant tori of the prior return study with the stated Diophantine frequency condition. The generic block result also assumes their positive phase volume. This study does not establish their existence anew. No numerical run proves the long-time statements. No physical realization or lifetime of a named share follows from a fixed address.

## Next native test

1. Identify a permitted varying corridor or independently admitted modal coupling. Check directed identity, base, sign branch, orientation and ancestry on both sides of re-resolution. An internal metric weight protected by the fixed-object rule cannot be varied for this test.
2. Record the actual inputs available before the decision on both directions. Keep the ordered event data, fields and independently determined local balances separate from the future strength. Using a balance generated from the proposed answer is circular.
3. Evaluate the raw opening and closing propensities, reconnection term, clipping, threshold and base. Compare the two strong visits with the contrast in the case note. The zero-work reference is a control. It cannot establish sensitivity to changing graph work.
4. In an admitted History with independent local variation, test whether order changes the output with competing inputs controlled. Withhold a later strength, check the predictor and compare the actual native products. A mismatch tests the proposed correspondence. It supplies no justification for adding a gain.

## Reproduction and provenance

The [source ledger](sources.csv) contains twelve verified source files with line locations at [MK-ULTRA b64366b63976](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14). See also r19 Formal Foundations §12.38 for the distinction between orbital and invariant persistence and Atlas 156 for the conditional capacity envelope. The [input ledger](input/joint_history.csv) matches the file of the same path in the preceding aera_ER_Return.zip, SHA-256 851ff8b3878b2e7ece03956d040318590c5b8967849b40c97bc390548fddacaf. Its 18 times and six addresses give 108 rows. Interior two-sided comparisons exclude the first and last time. The local forecast uses four field times ending at the decision, with one additional time for checking the outcome. No endpoint is joined back to the beginning.

Extract the archive and run these commands from its root with assertions enabled. The tested environment was Python 3.12.16 with SymPy 1.14.0.

~~~sh
python -I -B verify.py
python -I -B audit_sources.py /path/to/MK-ULTRA
~~~

The first command verifies the package and runs seven offline programs. The [recorded output](verification.txt) precedes creation of the package manifest. The optional second command verifies source digests against a local checkout without writing to it. Symbolic identities, exact labels and analytic arguments have distinct roles. Nothing here supplies new physical measurements.
