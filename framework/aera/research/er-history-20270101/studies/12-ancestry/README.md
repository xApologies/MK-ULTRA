# aera • Phase, History and ancestry from R1 to R2

1 January 2027 • Follow-up to aera_R2_History.zip • Scientific baseline r19

Start with [aera_R1_R2_Ancestry.pdf](aera_R1_R2_Ancestry.pdf). P1 remains on hold. ER200 retains its conditional metric reconstruction. Indefinite nonlinear stability remains open. This supplement leaves the sources unchanged. No coefficient was added or fitted.

## What was established

- In the archived H2 reconstruction the inherited environment can alter the prepared R1 surface. Its two equal inputs remain equal, so the net R2 exchange is zero. Neither a direct signed six-site phase read nor a witness binding the three occurrences appears in that exchange.
- The ordered QMO frame records provide enough information to recognize all continuing choices in the earlier six-site comparison when the current holdings and proposed site are also given. At synchronized update 2 this reproduces the conditional 1/12 transfer from 2 to 1 after receipt from 3. Both fixed-frame geometry checks accept every excluded proposal as well. No native D4 decision is inferred from these checks.
- A net amount does not fix the paths. Applying the scalar swap to every share crosses all thirteen shares, in conflict with the three one-way motions in the saved record. Ancestry protection applies to whatever the native witness actually covers. The available records leave six origin assignments for the three arrivals when only their joint motions and phases identify them.

## Proofs and data

| Question | Analysis | Test evidence |
|---|---|---|
| Where does earlier environmental memory reach R1? | [Preparation, symmetries and exposure](surface/surface.md) | [Reconstructed runner and E043/E050](surface/receipt.txt) |
| Which part of the marked History suffices? | [Local phase comparison and memory bounds](transport/transport.md) | [378 address tests](transport/decisions.csv) and [original QMO output](transport/receipt.txt) |
| Could historical affinity be the ER threshold? | [Directional support, scalar rows and activation](admission/admission.md) | [Exact signs and response tests](admission/check_admission.py) |
| Who can be selected before the exchange? | [Balances, one-hop paths and indistinguishable groups](ancestry/splits.md) | [72 synchronized transfers](ancestry/splits.csv) |
| Can all three be identified through re-resolution? | [Composition and token joins](ancestry/ancestry.md) | [Enumeration of all restricted joins](ancestry/check_ancestry.py) |

## What would decide the native question

1. Locate the pre-exchange artifact-channel data used by R1 and R2 for the specific six-site realization. Starting from the seed, compare the prefix 1, 4 with the synchronized update-2 prefix. At both, the current holdings and available moves agree. After the same site-3 receipt, the next proposed site-2 action has to differ. Check how the operative contact or its use changes at every silent opening. The derived test is a prediction to compare with source behavior.
2. At the synchronized receipt, trace the actual directed exchange. Show that the three-unit amount is required for every surviving admitted representative and that none of the five preexisting recipients moves back. Verify any actual alternatives and any inactive branch. The scalar value update alone admits multiple decompositions by origin.
3. Inspect the same relation and provenance records in the earlier 3-to-2 event and the subsequent 2-to-1 event. Find the occurrence-specific data behind the earlier split of two motion classes. Verify distinct matches for 12, 22 and 32 under transport, re-resolution and closure with the same five residents accounted for. Match the witnesses at every stage before invoking their composition. A missing observation does not establish physical loss.

## Reproduction

Extract the archive and run from its root. The five offline checks require only the Python standard library with assertions enabled. Tested under Python 3.12.16.

~~~sh
python3 -I -B verify.py
~~~

The first line verifies the package digests. The rest should match [verification.txt](verification.txt). Two further tests use the original source bytes in a local checkout of [MK-ULTRA, revision b64366b63976](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14). Replace the final path with its root.

~~~sh
python3 -I -B transport/replay_frames.py /path/to/MK-ULTRA
python3 -I -B surface/replay_surface.py /path/to/MK-ULTRA
~~~

The first replay verifies the digests of three QMO modules and calls their fixed-frame implementation separately for both corridor labels. The second verifies the recovered runner, its numerical input and two extensions, and compiles only the reviewed definitions. It uses NumPy, tested with 2.3.5. Its small test arrays isolate dependencies in the original functions. These are separate tests on different mathematical objects. No six-site hydrogen correspondence is assumed.

The [source ledger](source/sources.csv) records 33 paths, roles, line references and byte digests. The [mark graph](source/all_steps.csv), [site record](source/joint_history.csv) and [strand record](source/strand_history.csv) are byte-identical to the previous archive entries readout/all_steps.csv, source/joint_history.csv and source/strand_history.csv. Previous archive SHA-256 is 982dd18b35a7907d49c613d5f4d7b4227ce6312088a3865b363ecf002e7f9aa2. The synchronized 18-update strand record describes one comparison. The mark graph also allows different interleavings and orders. Its existence does not assert that the complete native History admits every interleaving.
