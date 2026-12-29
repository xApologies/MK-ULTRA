# aera · ER113 offline verification

Read the 14-page research note for the assumptions and proofs. Pages 3–4 describe the original field, pages 5–8 test activity and History, and pages 10–13 give the current and intervention calculations. ER113_decision.md records the scope and the proposed ER114 question.

## Reproduction

Extract the ZIP, enter ER113 and use Python 3.9 or newer with assertions enabled. The tests require only the standard library. They execute the original R10 script after checking its digest against the source index. No Library, network or repository access is needed to run them.

```sh
python -B verify.py
```

The expected output is results.txt. To check the extracted files with GNU core utilities and compare the output on a fresh run, use the following commands.

```sh
sha256sum -c SHA256SUMS.txt
python -B verify.py > replay.txt
diff -u results.txt replay.txt
```

## Evidence and scope

- The original inputs are contact.json, R10_verifier.py.txt and the unmodified ER array. The original environment tensor and the H2 archive input have the same digest. tensor_sources.tsv identifies both repository paths. The array is included once.
- ER113_sources.tsv lists 103 page-linked passages with full source digests from xApologies/MK-ULTRA at revision 97b4b6cc9476ea427347312d66c4a4512e3d8772. The build checked the cited source bytes and line ranges against the retained manifest and the links against the PDF. Reviewing linked originals requires repository access. The replay checks index coverage and bundled sources. It does not download or independently authenticate remote sources.
- inputs.sha256 identifies the outside working inputs, including the frozen PDF, ER97 and the roadmap. The two roadmap encodings are listed separately. SHA256SUMS.txt covers all enclosed files except itself.
- register113.py replays 24 static quotient orders, compares the three-seed chain with the actual C port and checks all four ordered reconnection types.
- tile113.py compares the 224 stored words directly. It uses both possible common hand encodings and both common persistence layers. It grants no new endpoint action.
- activation113.py compares three threshold conditions over 3,176 admissible weak orders. Auxiliary tests cover inactive values hidden below threshold, the affine update and overlap bounds for paired flag windows of lengths one through six. Weak orders encode only less than, greater than and equality. The overlap counts are combinatorial.
- recovery113.py checks backward reachability against direct path enumeration over all 256 directed square supports and 16 target sets. A fixed graph of host labels is a restricted diagnostic. A real recovery must retain its history and provenance.
- passage113.py checks the closure discrepancy and current ratio by exact polynomial identities before any division. It also tests directed nonnegative amounts, the effect of changing activation inputs, the simplified exchange symmetry and representative dependence of an event domain.
- contrast113.py checks the two-round coupled response with all 256 formal pairs of first-step flip patterns. Extra diagnostics check stress changes, sign-only isolation, rotations, the based loop and frame invariance. Sign-only variation is distinct from the fixed-sign comparison in ER112. At fixed mismatch with freely variable binary signs, changing only P1 affinity requires its cosine to be nonzero and another cosine to vanish. The product of sign products around the square is one, so a second sign-product change must go unseen. Conversely, changing both sign products is possible in the free sign model by flipping the intervening segment. This test provides no permission to rewrite the source hands.

The finite cases do not represent physical trial frequencies. None of these checks selects a coupling, an activation, a schedule or a physical route. The historical transfer, ordered ER link, candidate graph permissions and fixed metric remain separate throughout.
