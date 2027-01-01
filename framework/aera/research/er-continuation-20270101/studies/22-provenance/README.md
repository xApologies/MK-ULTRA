# aera · ER memory and activation

Research checkpoint · 1 January 2027 · [Five-page report](aera_ER_Memory_Provenance.pdf) · [Two open questions](open_questions.csv)

## Correction to the previous checkpoint

The reconstructed H2 routine chooses how much adjacency memory to blend and how much to retain. The products $81/100$ and $9/100$ follow from those choices. The [source audit](source/provenance.md) gives the precise lines and explains the interpretation of retention. No physical derivation of the underlying tenths was found. Here E denotes the normalized sum of the two directed exchanges. A reduction in stored adjacency memory implies no energy loss.

This correction supersedes any reading of aera_ER_PreResolution as a derivation of physical fractions or a universal decay rate. That archive is unchanged. No fitted coefficient, physical gain or new ER rule is proposed. P1 stays paused, r19 remains frozen and the ER200 metric reconstruction remains conditional. Indefinite nonlinear stability is outside the proved result.

## How to read the evidence

1. **Exact result within the matched reconstruction.** The [memory proof](memory/retention.md) leaves five blend fractions unspecified. In the stated three-cell comparison the R4 candidate difference is positive for every finite number of matched cycles and tends to zero. Its decay rate depends on the fractions. The [selection analysis](selection/selection.md) explains why R5 accepts both histories in this test and how its decision can vary in other inputs.
2. **What a decision can change.** The [gate analysis](gate/gate.md) shows why R5 cannot control the next R2 transfer within the same call. It also gives sufficient conditions for a difference after supplying a fresh preparation with the inherited environment. The [orientation analysis](orientation/orientation.md) separates coordinate changes, chirality records and physical changes of direction.
3. **Checking the arithmetic from outputs.** The [three-reading inverse](order/recovery.md) uses the contact memories at marks 3, 5 and 6. It distinguishes the 14 exposure streams of the specified 20 orders. The six ambiguous pairs differ by silent marks. Recovering the two fractions from the simulator checks its behavior only.
4. **Numerical control.** The [return test](order/return.md) and [120 readings](order/reentry.csv) use the archived inputs. On a supplied E043 restart the full environment gives 14 response classes and a full reset gives one. Fresh equal components have zero net transfer. These counts do not establish an automatic return or preservation of a single Helicon.

The next test must identify the same directed occurrence before and after re-resolution. Use the native opening and closing rules, the neighbor contribution and the base weight to predict the effective weight before inspecting the later exchange. An observed change of gross exchange per available stock is an independent comparison quantity. Equating it to the physical weight by choice would assume the correspondence being tested.

## Reproduction

The [source index](sources.csv) identifies 17 files in [MK-ULTRA at b64366b63976](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14), including GR QMO. The deferred repository replay reads those files from a local checkout. The [input table](inputs/all_steps.csv) is byte-identical to input/all_steps.csv in aera_ER_PreResolution.zip, whose SHA-256 is bb262a9297197af9255ff87012c98eb22d612037450d9843628b0b21bfdc3881.

Extract the archive and run from its root. The tested environment used Python 3.12.16, SymPy 1.14.0 and NumPy 2.3.5. Keep assertions enabled.

~~~sh
python -I -B verify.py
python -I -B replay.py /path/to/MK-ULTRA
~~~

The first command checks the package digests and runs six offline checks. [Verification output](verification.txt) records those checks before packaging. The second command is optional and needs the pinned repository files. It checks their digests and executes selected functions of the reconstructed runner and extension. See the [replay log](replay_log.txt). Exact algebra, finite controls and numerical assertions have different scopes. The mathematical arguments and their hypotheses are in the linked notes.
