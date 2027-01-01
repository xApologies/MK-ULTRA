# aera • The silent move

Research checkpoint, 1 January 2027. [Five-page report](aera_ER_Silent_Mark.pdf). Read the question in three parts. Is there an earlier difference, does a physical action use it, and does the selected bridge have a different strength?

## Results and limits

| Question | Result | Evidence |
|---|---|---|
| Which endpoint was silent? | Site 0 on both matched passages. The informative comparison is whether it moved before or after 5. In synchronized rounds a single timed transfer identifies that order. | [All reachable histories in the phase projection](marks/clock.md) |
| Can the inherited word be read? | In the conditional QMO replay, yes. All 20 histories are distinct before the next decision. The evaluator checks their integrity and gives the same next displayed law at the same marked input. | [Source replay](replay/frames.py) |
| Does the swap turn the Helicon? | Frame covariance cancels it. Fixed reversible transport on one ring with equal winding also cancels it. Actions on one physical mode could distinguish it. Their assignment is open. | [Two cancellation proofs and a geometric example](transport/transport.md) |
| Can physical silence be assumed from the phase? | No. In 60 cases the projected silence has a nonzero gap with positive historical affinity. The historical stress contrast of 1/24 under matched signs is even across the two endpoints. | [Historical affinity and stress](affinity/affinity.md) |
| Can a surviving record differ? | Yes in the H2 observation experiment. R5 and R6 choose the same pair. Some R7 entries distinguish the order. Removing the silent samples removes this A/B contrast. | [Selection and timing](selection/selection.md) |
| Where does a difference appear? | The opposite contact is informative before firing in 400 matched two-round controls. The returning candidate changes only after firing in the specific A/B comparison. | [Opposite contact and rank proof](selection/opposite.md) |
| Does the effective bridge strength change? | The unforced D2 comparison forces the same normalized products on the two strong contacts at the measured times. A direct injective conversion of the varying candidate entry is incompatible with this. A general native conversion remains unestablished. | [Activation, clipping and field constraints](response/response.md) |

The QMO and H2 controls consume a common projected event schedule in separate tests. No implemented source connection between them is presumed. H2 here is a reconstructed corridor calculation. Its six sample locations do not constitute six independently selected physical links. Stock sampling after each mark and the zero reference slot are supplied diagnostics. The H2 numbers use the existing program settings only for a source comparison. No H2 blend or delay is adopted as a physical constant. The signed phase interpretation of the historical mismatch is tested conditionally. D2 is an exploratory field comparison, distinct from the mark updates.

## Next discriminating calculation

Use the inherited event word of the same occurrence before the firing decision. At the third sample or on the corresponding native stage, check for an admitted physical orientation action and the actual preselection observables at contact 2 and the two neighbors of contact 5. Trace the native evaluated opening and closing propensities, reconnection term, current activation and base. Predict the clipped product independently of the field at cut 4, then compare it with that field. If only the fixed frame, fixed-path transport, or the delayed local candidate is available, those routes fail on this pair. A new coupling to a rank, time flag or memory entry would change the model.

P1 remains on hold. The r19 baseline and conditional ER200 metric reconstruction remain unchanged. No repository writes, physical coefficient choices, physical stability claim or quantum gravity closure.

## Reproducibility

The [ledger](sources.csv) lists ten pinned source files in [MK-ULTRA revision b64366b63976](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14). The [mark graph](input/all_steps.csv) and [synchronized field record](input/joint_history.csv) are unchanged from aera_ER_Firing.zip, archive SHA-256 b238c1cf17d1531d4b147b0862fe8a1331d3210c2f5d8709f6c5e43e6a8017f2. Individual file digests are in [SHA256SUMS.txt](SHA256SUMS.txt).

Tested with Python 3.12.16, SymPy 1.14.0 and NumPy 2.3.5. In the extracted directory use the first command for all six offline checks. The second requires the pinned checkout. It verifies the source identities, imports the three QMO modules and executes selected H2 function bodies from that checkout. Keep assertions enabled.

~~~sh
python -I -B verify.py
python -I -B replay.py /path/to/MK-ULTRA
~~~

[Offline log](verification.txt) omits the digest check line because the log was generated before packaging. [Source replay log](replay_log.txt) includes exact QMO results and numerical H2 program controls. The proofs specify separately which results hold independently of the H2 settings.
