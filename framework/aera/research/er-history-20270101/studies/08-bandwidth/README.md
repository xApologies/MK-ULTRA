# aera • What History determines about Helicon transfer

1 January 2027 • Astraeus and Vera • Continuation of the six-site Helicon study

Start with [aera_Bandwidth_Transfer.pdf](aera_Bandwidth_Transfer.pdf). The frozen r19 baseline remains unchanged, P1 is paused and the ER200 metric reconstruction stays conditional. This supplement introduces no adjustable coefficients. Its proposed comparison between a wave update and a round of marked advances is a structural assumption. It does not introduce an elementary time scale.

## Main result

The two incoming field samples or three incoming storage snapshots suffice for the signed net transfer of the specified traveling wave, when the sites are ordered and orientation can be recovered. The orientation determines which neighbor receives the amount. For the original holdings and the previously selected backward one-turn class, continuity alone also determines the fractions $3/5,3/8,0$. The signed phase History supports positive balances and the inherited winding at every intermediate step of a marked realization. Bare relative phases can erase the information that distinguishes the two travel directions.

The permission to make an actual material transfer remains open. The restricted QMO action preserves the fixed geometry. Site amounts defined solely by that invariant geometry cannot show the required redistribution. The original r19 event algebra distinguishes an ER transfer X from a frame re-expression. The wave amounts supply an exact test of any proposed identification of that X. The calculation does not force all admitted configurations to carry this content, authenticate a specific schedule, prove indefinite nonlinear stability or imply quantum gravity closure.

## Proofs and tests

| Question | File |
|---|---|
| Can the original balance and the signed turn fix the current, without the wave current formula? | [One-turn theorem and cut test](balance/circuit.md) |
| Which graph weights and transmission bound follow from the field? | [Graph wave and Bandwidth projection](sector/transfer.md) |
| Which phase predicts a transfer? What information can a complex path sum lose? | [Local formula and phase comparison](phase/phase.md) |
| How can a reader replay the forecast with only the older observations? | [Three-reading theorem](replay/storage.md), [predictor](replay/predict.py), [comparison rows](replay/predictions.csv) |
| Can the original frame update change an invariant site amount? | [Projection and reflection test](frames/frames.md) |
| Do identical transfers and signed orientation coexist at all stages of a marked round? | [Lift along the ordered event list](lift/word.md) |
| What do original products over returns say about the move fractions? | [Counting, symmetry and memory](history/online.md) |
| Does a phase shift also reproduce the path weights? | [Phase selection and unequal accepted masses](selection/phase_selection.md) |

## Keep the mathematical claims distinct

1. The graph wave uses the symmetric allocation of its invariant. Its positive local stocks and no-counterflow routing are specific to the traveling sector. The two-way spectral weights act on fields. The one-way fractions route the content. They have different domains.
2. The one-turn calculation uses the observed stock pattern, backward moves or waits, and a displacement constraint. This determines aggregate transfers. It leaves individual identities underdetermined.
3. The marked realization uses one existing labeled matching. Its 720 tested permutations per round are schedules of six distinct marks. They are unrelated to the number of paths made up of moves and waits. A lifted phase and the incoming labels must be retained.
4. The path probabilities concern a projection of primitive words. The first-return test assumes the indicated allowed choices, a product-preserving projection, reflected reversal and agreement of local and block first steps. The all-phase selection result uses a separate full-block marginal test. Neither calculation manufactures raw event weights. Existence of the labeled matching is independent of these distributional tests.

## Exact inputs and reproduction

[Source ledger](source/sources.csv) lists the pinned MK-ULTRA repository paths, file digests and links. The main texts are r19 chapters 1, 2, 12, 28, 30–33, the canonical GR QMO and the exploratory ER–Time Shell Integration checkpoint. QMO line numbers refer to that pinned canonical file. The six-site study uses two unmodified CSVs from the prior aera_Helicon_History.zip, SHA-256 4c8a8db6da3159dc8bb3c7d87ea802b40c2a320bf8fbe7f3939393db8a011c4f.

- [joint_history.csv](source/joint_history.csv) contains 18 updates at six sites. The bond indexed by j points to j+1. A negative current points backward. The last five columns use units of 1/36 of total wave energy. Q measures normalized bridge contrast and is not a native LinkAct test.
- [strand_history.csv](source/strand_history.csv) gives 36 labeled shares at each update. M moves to the preceding site. W waits. Angles are recorded in sixths of a turn.
- The records were generated in the previous mathematical comparison. Replaying them checks signs, inputs, counts and exact identities. It is not independent experimental validation.

In an extracted folder with Python and SymPy available, run

~~~sh
python3 -I -B verify.py
~~~

The [runner](verify.py) checks SHA256SUMS.txt and executes eight programs locally. It has been tested with Python 3.12.16 and SymPy 1.14.0. See the [stored verification output](verification.txt). The extracted results should match it after the additional digest confirmation. All quantities in the tests use exact arithmetic. The proof notes explain the general statements beyond the finite records.

## Continuation

For update 2 find the native oriented link from site 2 to site 1 in the same normalized configuration, with the available starting control, activation and event witness. The compared amount is 3/36 of the total. Site 2 simultaneously receives the same amount from site 3, so its final stock alone cannot prove a transfer. Test the ordered X events against (32.183–196), the actual configuration assembly and (32.405–410). Check both the native content comparison and the permissions of the intermediate states. To distinguish the fixed and moving graph hypotheses, a second input must probe a bond with nonzero field difference where their weights differ. Keep P1 on hold and preserve the conditions on ER200.
