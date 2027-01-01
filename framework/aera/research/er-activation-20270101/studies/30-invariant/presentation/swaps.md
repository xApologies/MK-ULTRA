# Which changes of presentation preserve the corridor reading?

A proposed scalar at a marked address must agree on all admitted presentations of the same input. The scope of that equivalence must be fixed before inspecting the output. Defining the classes by the desired scalar would decide nothing about the existing theory. See [r19 (12.84–85)](https://github.com/xApologies/MK-ULTRA/blob/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc/framework/aera/r19/edition/chapters/0012-FormalFoundations.md#L1115-L1127) and [(12.201–202)](https://github.com/xApologies/MK-ULTRA/blob/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc/framework/aera/r19/edition/chapters/0012-FormalFoundations.md#L2732-L2753).

## Waiting and marking are separate tests

The [two path conventions in §32.25](https://github.com/xApologies/MK-ULTRA/blob/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc/framework/aera/r19/edition/chapters/0032-C17.md#L386-L398) permit finite words, whose unit is the empty word, or path classes, where the insertion and removal of constant waits must preserve the class. The class convention also requires compatible concatenation and preservation of endpoints, admissibility and transport. [§32.86](https://github.com/xApologies/MK-ULTRA/blob/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc/framework/aera/r19/edition/chapters/0032-C17.md#L1335-L1344) treats reversal and cancellation separately.

In the [supplied projection](../input/all_steps.csv) a zero-debit mark does not change the stocks. It still advances a phase coordinate. A zero payment alone cannot certify a constant lifted path, and a projected phase change alone cannot certify a native primitive event. In the retained-frame branch [(32.380b)](https://github.com/xApologies/MK-ULTRA/blob/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc/framework/aera/r19/edition/chapters/0032-C17.md#L5026-L5046), a separately admitted event appends its context. The [QMO assembly and its endpoint key](https://github.com/xApologies/MK-ULTRA/blob/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc/api/gr-qmo/mk43_integration/native_configuration_correspondence.py#L125-L166) distinguish the full record from the displayed marginal.

If the declared input identifies exactly the paid observations on these controls, deleting silent marks loses information used by the full-sample H2 reading. This tests that particular quotient. Identifying actual silent marks with admissible waits in the native carrier remains an additional premise. A computation run only on paid observations instead defines a different readout.

## Exhaustive adjacent-swap test

The [square argument in §31.125](https://github.com/xApologies/MK-ULTRA/blob/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc/framework/aera/r19/edition/chapters/0031-C16.md#L1546-L1550) concerns a different, four-feature example. The underlying finite argument applies whenever adjacent admissible swaps generate the tested equivalence. For any scalar output at a fixed cut, equality across every edge in a connected component implies equality throughout by chaining. A single strict split disproves descent there. This is a test on the selected histories, not on all inputs of a state transport operator.

Take the 400 words with two successive rounds, each marking every site once in an order allowed by the projection. Each unordered adjacent swap is counted once if both words are allowed. A paid observation records the donor, debit and all stocks after the payment. The [checker](check_swaps.py) enumerates 1,200 legal swaps. Of these, 640 exchange two payments. The other 560 preserve the paid observations and connect the words within exactly 36 paid-observation classes.

- For 240 swaps of two silent marks, every stock snapshot is unchanged. The six-slot memory calculation is identical throughout.
- For 320 swaps of a payment and a silent mark, all exchanged marks occur by sample 11. Each swap changes the returned corridor vector somewhere by sample 12. All 36 classes contain at least one such contrast.
- At slot 5 alone, 32 of the 36 classes split at sample 11 and 32 split at sample 12. Subsets can be tested more sharply by matching both local stock histories and the normalized gross input at every sample.

| Mixed swaps | Pairs | Different corridor at 5 after mark 11 | Different corridor at 5 after mark 12 |
| --- | ---: | ---: | ---: |
| All | 320 | 204 | 210 |
| Also matched on local observations | 120 | 60 | 63 |

Of those final 63 locally matched contrasts, 22 occur with the same maximal candidate at 5 in both words. These counts concern a projected comparison. Sample 11 is a possible earlier diagnostic. It is not an identification of a native activation clock.

Strict differences use disjoint outward rational enclosures. Equalities use structural equality of the arithmetic expressions. At each step an exact identifier for an input is the pair of its rational adjacency write and its earlier corridor expression. The program requires all possible maximizers to have the same identifier. A maximizing candidate is exactly one. Other candidates use the local and maximizing identifiers. The new corridor expression is determined by the prior corridor and candidate expressions. Equal identifiers therefore prove equality by induction. Unequal identifiers alone are never treated as proof of different numerical values.

## Address and direction

A consistent renaming carries a marked site, selected incidence, entire input and output together. If only an address is retained, a single incident edge value gives a scalar there only when the edge can be recovered from admissible data or all allowed choices agree. An unmarked list of incident data can instead be regarded as a class under the declared symmetry. No averaging is forced. [Chirality §7.1](https://github.com/xApologies/MK-ULTRA/blob/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc/framework/aera/r19/edition/chapters/0007-Chirality.md#L13-L15) keeps boundary order unless a declared symmetry identifies the reverse. A symmetric stock sum cannot by itself select the directed occurrence from 0 to 5.
