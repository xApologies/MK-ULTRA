# aera · What reaches activation before re-resolution?

Checkpoint for 1 January 2027. Begin with the [six-page report](aera_ER_PreResolution.pdf). The two research questions are marked **OPEN** in [open_questions.csv](open_questions.csv), with the relevant exclusions and criteria for updating each one. Preserve the frozen r19 baseline, the conditional ER200 metric reconstruction and the hold on P1. This supplement introduces no free physical coefficient. It does not establish indefinite nonlinear stability or quantum gravity closure.

## Result

A controlled replay of the archived H2 routine shows how **numerical memory of earlier gross exchange** can affect a later R4 corridor candidate when the present R1 surface and R2 transfers are identical. The exposure order matters. The code does not need an explicit chronological word for this effect. The two inputs to the replay were supplied, and no native rule has identified that corridor candidate with the effective ER weight.

| Input before an activation | What the inspected mathematics can read | What remains open |
|---|---|---|
| Current event order | The frame record keeps completed marks. Visibility depends on the local observation and its evaluation time. H2 can carry prior exchange differences into R4 before R5. | A binding to the rate arguments at the actual native update. A new R2 record cannot select the exchange that writes it. |
| Orientation | r19 allows local Helicon and chirality inputs. N.7 uses relative mismatch and signs. The fixed-frame code cancels changes of frame in the transported mismatch. | An independently derived physical change of mismatch and its quantitative effect at fixed other inputs. |
| Previous bridge state | r19 reads the incoming activation. In D2, three calibrated numerical strengths through the present usually suffice to reconstruct signed memory given the two gaps and the law. | Whether those earlier strengths or equivalent state data reach the propensities. A binary label alone is insufficient. |
| Direction and occurrence | The addressed R4 candidate contains more distinctions than its pooled score. The paired tests use a fixed mapping of contacts. | The actual occurrence match through closure, two directed products and their relation to one symmetric strength. |

## Research files

- [Local event order and matched continuation](history/history.md) gives the 30 adjacent swaps, the two-prefix test, 12 matched cycles in the original routine, 48 exact checks and the infinite-cycle decay proof for this control.
- [All 20 orders](exposure/exposure.md) derives the update of adjacency memory and proves what can be recovered from it. [Results](exposure/results.csv) contains four sampling comparisons. The digit columns encode the normalized exposure difference. The last column is the H2 pooled R4 candidate strength.
- [Activation calculation](activation/reader.md) gives a direct test for order sensitivity, a two-update composition test, the clipping exceptions and a signed local discriminator. The function compare in [check_reader.py](activation/check_reader.py) accepts incoming activation, two ordered triples of opening, closing and neighbor terms, and optionally a common suffix. It assumes the same contexts in both positions.
- [Orientation restrictions](orientation/orientation.md) tests the first donor under the stated delayed correspondence and gives a local uniqueness theorem under additional spectral hypotheses.
- [Prior bridge state](state/state.md) derives a past-only inverse, its singular exception, an informative sign test and a consistency requirement. The function predict in [check_state.py](state/check_state.py) uses the three normalized strengths and the preceding and current D2 factors. It does not choose a rate or supply missing observations.

The H2 inputs use a fixed three-cell test with two exposed slots, one closed slot and source coefficients. These archived numbers are simulation inputs. They are not proposed as new physical constants. The all-orders experiment reintroduces each saved set of loads on copies and carries the environment forward. The separate matched continuation supplies common loads once after the difference is written, then runs internally. The clock and the embedding are choices for testing sensitivity. No correspondence from either to a physical ER schedule is assumed.

## Continue at the first eligible update

1. Trace the earliest legal input from R2 adjacency memory or a completed event record into the ER propensities, the neighbor term or the base on the same directed occurrence. Check what R4 can carry into R5 and what survives a return. Keep R4 candidate strength separate from LinkAct and from a D2 amplitude. Do not substitute the H2 recurrence for a missing ER law.
2. Compare the two prefixes $(4,1)$ and $(4,3)$ before their third mark and again at a common later input. Track the common donor control separately from a swap of the first two donors. Retain all changed inputs. To attribute an effect to orientation alone, hold the independent load and order data fixed and verify a genuine change of mismatch.
3. When the source supplies the two clipped activation updates and bases, compare the actual products. Check both directions and whether the physical law permits each history. Compare the next strength with an independent prediction from the earlier readings. A difference on matched complete unforced D2 states would challenge that correspondence. It is not confirmation.
4. Change either open status only with direct evidence for the indicated claim. Keep negative controls, including matched binary decisions, static frame transformations, a memory reset and end-only sampling. The test of one hypothesis does not exclude other native activation mechanisms.

## Provenance and reproduction

[Sources](sources.csv) lists 16 paths, locations, Git blob identities and file digests at [MK-ULTRA b64366b63976](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14). The [moves](input/all_steps.csv) and [synchronized record](input/joint_history.csv) are unchanged from aera_ER_Activation_History.zip, SHA-256 dcc5229a346ea72be03171ebfcd9bfa79c31340ae5278c70efdabb496330b9c6. The earlier checkpoint includes the derivations of the ordered and paired assumptions. Its weak-bridge predecessor treats the fixed-sign stability restriction. All are research comparisons. The supplied inputs do not constitute a measurement of link strength.

From the extracted root, run the five offline checks with assertions enabled. Tested with Python 3.12.16 and SymPy 1.14.0.

~~~sh
python -I -B verify.py
~~~

The first line verifies the package digests. Compare the rest with [verification.txt](verification.txt). The optional original-code replay uses NumPy 2.3.5 and the pinned checkout, and verifies the two source digests before using eight reviewed functions. Run the following from the same directory.

~~~sh
python -I -B exposure/replay_all.py /path/to/MK-ULTRA
~~~

This includes the [two-prefix replay](history/replay_h2.py) and the [complete schedule replay](exposure/replay_all.py). Compare the full output with [receipt.txt](exposure/receipt.txt). The first part is also available in [h2_receipt.txt](history/h2_receipt.txt). The checkout is external to this package. No repository file is written by the replay.
