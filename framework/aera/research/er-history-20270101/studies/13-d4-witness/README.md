# aera • D4, occurrence witnesses and ER activation

1 January 2027 • Follow-up to aera_R1_R2_Ancestry.pdf • Frozen r19 • P1 on hold

Start with [aera_D4_Witness.pdf](aera_D4_Witness.pdf). This research supplement preserves the conditional ER200 metric reconstruction. It does not establish a native selection of 1/12, indefinite nonlinear stability or quantum gravity closure. No coefficient was introduced or fitted.

## Decision

The saved Helicon comparison supports a reversible distinction for the three arrivals. A common activation and the checked channel or frame data alone leave the individual correspondence unresolved. The native verdict is **ma**, insufficient evidence under the E02 occurrence criterion. This is compatible with the formal requirement to preserve declared identities.

The most informative next source test is local. At the opening of synchronized layer 2, identify the two residents at site 3 whose preceding motions were both waits. Determine from an independent D4, History or ER record whether either crosses to site 2. In the compact family only the recorded rule leaves both in place. That rule sends 3, 7 and 35 on the earlier link and 12, 22 and 32 on the target link. A gate chosen to enforce those movements would invalidate the inference.

Separately, verify the receiving evidence for all three on the same ordered History. Even sending the intended group does not settle this test. Compare the actual source, transported and receiving records, account for the residents and check closure. Keep each incoming residue or equivalent association until the new record is securely matched. The proof is about recoverable correspondence, independent of the names used in the audit.

## Reading guide

| Subject | Derivation | Checks and data |
|---|---|---|
| Structural channels, template and populated example | [D4 comparison](channels/channels.md) | [Runner replay](channels/receipt.txt) |
| Minimal inherited distinction in a specified family | [Inverse proof and intermediate states](witnesses/witnesses.md) | [Graph, permutations and collision check](witnesses/check_witnesses.py) |
| What activation can distinguish | [Threshold, joint pairing and closure](activation/activation.md) | [Exact finite controls](activation/check_activation.py) |
| Selection from earlier History | [Seven cases and forward reconstruction](joint/selection.md) | [Route comparison](joint/routes.csv), [all decisions](joint/decisions.csv), [cyclic candidates](joint/cycles.csv), [prefix counts](joint/prefixes.csv), [predictions](joint/forecast.csv) |
| Source requirements versus the QMO calculation | [Receipt experiment](joint/replay.md) | [Original evaluator replay](joint/receipt.txt) |

## Reproduction

Use an extracted copy and a terminal in the extracted directory. Python 3.12.16 was used here. The first command runs five offline programs, checks the package digests and compares regenerated tables byte for byte. See [verification.txt](verification.txt) for the run before adding the package digest list. The digest check adds one line.

```sh
python3 -I -B verify.py
```

Two optional source replays use an existing local checkout at revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14 of [MK-ULTRA](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14). Replace the example checkout path below with that checkout. The channel test used NumPy 2.3.5. These replays check source digests before invoking the relevant routines.

```sh
python3 -I -B joint/replay_witness.py /path/to/MK-ULTRA
python3 -I -B channels/replay_channels.py /path/to/MK-ULTRA
```

The package contains the diagnostic scripts and receipts. It does not redistribute the external repository. The [source ledger](source/sources.csv) lists the 24 inspected references used here with pinned links, content digests and scope. This is a targeted investigation of available mathematics and implementations. An unexamined finer realization could provide additional distinctions.

## Provenance of the comparison

- The [site record](source/joint_history.csv), [strand record](source/strand_history.csv) and [marked transitions](source/all_steps.csv) match the source directory of aera_R1_R2_Ancestry.zip byte for byte. Its SHA-256 is bd5678aa2027ad42b0daa13d07c8a449c6ffaa6ff9049d5c270360850719c35e.
- The earlier cyclic construction is history/check_history.py in aera_Helicon_History.zip. The archive SHA-256 is 4c8a8db6da3159dc8bb3c7d87ea802b40c2a320bf8fbe7f3939393db8a011c4f. The individual file digest is given in the inverse proof.
- All 36 labels are audit references in this comparison. They carry no independent physical interpretation. The two-motion inverse fit, seven-route test, broader family of 70 cycles and forecast use different explicit assumptions. Their counts apply only within their respective tests.
