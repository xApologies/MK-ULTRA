# aera • Working backward from quantum gravity
1 January 2027 • Supplement for Genesis • Frozen r19, GR QMO, ER200 and the later circulation work

Read [the six-page note](aera_QMO_Reverse.pdf) first. This is an inverse problem. Start with two physical gravitational polarizations, a metric and a quantum evolution. Ask which features of those outputs can be recovered from one admissible ER and Helicon History. Keep P1 paused. The frozen paper, repository, earlier audit rulings and conditional metric reconstruction have not been changed.

## Main result

A finite fixed ER graph satisfying the stated bounds has a unitary representation of its unforced wave law. The seven route comparisons recover one signed wave from three inherited classes, with the recorded orientation and parity. A site-dependent frame derived from the moves and waits matches the sampled double-angle rotation exactly. This comparison cannot identify the rotation generator between samples. It also cannot choose the route. The second independent spatial pattern fails to travel at the saved frequency. The scalar moving-bridge linearization cannot supply two such responses even when the edge amplitudes react.

There is a conditional alternative. Two independently admitted local angular components transported in synchronized frames would each carry the same fixed-graph wave. Neither the number of inherited classes nor the unitary representation establishes that physical premise. No arbitrary coupling, scale, edge strength or fitted physical coefficient enters the new proofs. The two-component hypothesis is explicit. The fixed r19 illustration and the moving six-site comparison have different data and are not identified.

## Calculation map

| Question | Derivation | Exact checks |
|---|---|---|
| Does an exact reversible quantum step exist for the free recurrence? | [Fixed graph](fixed.md) | [32-site example and modal algebra](checks/check_fixed.py) |
| Can the class counts recover the wave? Can both spatial patterns propagate? | [Moving graph](transport.md) | [Inventory](checks/check_class.py) and [coupled linearization](checks/check_moving.py) |
| Do the actual class updates agree with a sampled spin-two action? | [Orientation and conditional local pair](orientation.md) | [Event and frame calculation](checks/check_orientation.py) |
| How much of a quantum amplitude survives compression? | [Phase and norm](phase.md) | [Lossless dimensions](checks/check_phase.py) |
| What independent record would resolve the route? | [History reconstruction](history.md) | [Overlap matrices](checks/check_history.py) |
| Can scalar rescaling supply a missing polarization? | [Metric screen](screen.md) | [Shear and assignment exchange](checks/check_screen.py) |

Notation is local to each proof. In particular P in the fixed-graph proof is a wave compression, P in the moving calculation is a cyclic shift, and the cube root of unity in the orientation note is unrelated to the native action scale. The class names are inherited from the earlier comparison. No computation here derives their initialization or elevates D2 to original activated physics.

## Reproduction

Extract the entire archive. Use Python with SymPy installed in its environment. Tested with Python 3.12.16 and SymPy 1.14.0. In the extracted directory run

```sh
python3 -I -B verify.py
```

The runner verifies [file digests](SHA256SUMS.txt) and runs seven programs offline. Leave assertions enabled. [Archived output](verification.txt) omits the extra digest confirmation printed after packaging. The programs check identities and finite data. The general arguments and limitations are in the notes. A successful check of a discrepancy means the proposed identification failed its test.

The [ER200 source replay](ER200_replay.txt) was run separately with the original script and 35-row register at the pinned revision. Its final README reference means the original ER200 supplement. To repeat that check in a checkout of the same revision, run

```sh
python3 -I -B framework/aera/research/er200-metric-recovery/check_metric.py
```

The initial register counted 31 passes, the amended version 35. A later scope review counted 15 scoped passes, 19 partial results and one compatibility finding. These are different questions about evidence. The replay checks the recorded statuses and the metric identities. It does not independently reproduce every historical physics assertion.

## Evidence

[Source ledger](sources.csv) gives file hashes, locations and direct links to the [MK-ULTRA revision](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14). The maintained canonical QMO governs the status of recovered checkpoints. The separate D2 equations supply a test model. The finite graph illustration uses exactly the values in r19 Figure 2.1.

Library cross-checks included aera r19.pdf, §§1.31–32, 1.42 and 2.3, especially pp. 100 and 201–202, Graviton Audit(4).md v2.0, aera_Graviton_Audit_Reconciliation.pdf p. 1, aera_r19_QMO_audit.pdf pp. 1 and 11–14, aera_Graviton_reverse.pdf pp. 5–10 and aera_ER200_Reverse_Audit.pdf p. 1. The earlier scalar branch split and conditional angular construction motivate testing propagation on the newer History. This supplement does not assume that their graph and this one coincide.

The operator method in [fixed.md](fixed.md) uses Higuchi, Segawa and Suzuki, [Spectral mapping theorem of an abstract quantum walk](https://arxiv.org/abs/1506.06457), Eq. (1.2), as a mathematical construction. Its use is external to QMO. The candidate operator is derived from the r19 recurrence. No new empirical data were used.

The archived inputs are byte-identical copies of source/joint_history.csv, source/strand_history.csv and joint/decisions.csv from aera_D4_Witness.zip, now together in input. The saved route is row 5. Prior package digests follow.

| Earlier package | SHA-256 |
|---|---|
| aera_D4_Witness.zip | 6db2d275ab0e8b7ccdfa8d6c7c08a6d9d2fb686983e1d6b7776fc136395d3567 |
| aera_Helicon_History.zip | 4c8a8db6da3159dc8bb3c7d87ea802b40c2a320bf8fbe7f3939393db8a011c4f |
| aera_Persistent_Circulation.zip | d5387fa92b695b852a6086ad2a6753475cb3263ae93fbec82dea3d6efd1b167d |

## Continuation

Identify two independent perturbations of a single admitted gravitational Helicon at the same propagation direction, clock, History and background. Obtain their native angular changes and rotation generator independently of the target metric. Propagate both under the allowed generator with actual orientation transport. Compare the resulting metric shear from the reciprocal cone to the full Time Shell differential, retaining the changes of covectors and weights. Demand two independent responses, the same calibrated dispersion, preserved constraints and physical source strengths on that same state.

This is a necessary local test. Establishing the full theory would also require the quantum vacuum and interacting dynamics, the long-wave and classical limits, universal matter coupling and control beyond the tested linear sector. Indefinite nonlinear stability remains open.
