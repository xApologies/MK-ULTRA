# ER97 | Source boundaries and replay

## Record inspected

The comparison starts at the ER90 handoff revision af5fd5d120060b31ed6fd5390044fb1ecfcc5c74 and uses the [reviewed GitHub revision](https://github.com/xApologies/MK-ULTRA/tree/97b4b6cc9476ea427347312d66c4a4512e3d8772) 97b4b6cc9476ea427347312d66c4a4512e3d8772. This revision contains ER91–96 and CORRECTIONS.md. The comparison listed two newer commits. The r19 chapter sources and maintained GR/QMO used here did not change. The chapter line citations in source_map.tsv are relative to the repository root.

| Evidence | SHA-256 |
| --- | --- |
| Supplied frozen r19 reader, 3,516 pages | 2cb4a6d4c407b452f095d5625b49c360b214df82837ccfa12e09bc07b3669c34 |
| Maintained GR/QMO canonical Markdown | b87026acda316dda4eb9404e0c26bbde20dd86d7b548f80ea0139c47b377a283 |
| ER96 snapshot SHA256SUMS.txt | 187c2bde3b09ab0b56baf73f03ff32236bb065e941ba17ffc187173be26c264e |

The reader is frozen. Use the r19 chapter locators for its claims. The maintained GR/QMO and the reader’s embedded reconstruction have different revision histories. The FO and ER reports test stated constructions. The three supplied reviews were matched by digest and considered for their objections about supplied dynamics, tensor admission, the physical projection and the continuum limit. They supply no additional field equations. This package contains no private review text.

## Where the registered dependencies lead

Within framework/aera/native, handles.tsv points to the following one-based lines. The inherited objects refer back to canonical sources. An arrow in the registry alone does not evaluate a coefficient.

| Handle | Native object | Relevant reading |
| --- | --- | --- |
| @genesis_field | objects/052.jsonl line 8 | GR/QMO lines 26665–26703 and Atlas (28.32) for the historical recursion |
| @resolution | objects/098.jsonl line 10 | (N.21) identifies equal outputs of a specified readout |
| @bandwidth, @bandwidth_master_equation | objects/014.jsonl lines 4–5 | GR/QMO lines 26815–26845 for the historical equation, 27090 for the index entry |
| @persistence | objects/084.jsonl line 7 | Compare (N.4) with GR/QMO lines 26930–26958 before interpreting the final factor |
| @chirality_history | objects/025.jsonl line 2 | (7.7–8) propagates supplied chirality along inheritance |
| @orientation_history | objects/081.jsonl line 16 | Carry the orientation through the same relabeling of the marked channels |
| @relational_history | objects/098.jsonl line 2 | (8.2–5) and (10.151) govern the respective History constructions |
| @integration_metric_readout | objects/066.jsonl line 11 | edges/150.jsonl lines 434–438 retain the hypotheses of the fixed point and original Time Shell projection |

Registry edges 367, 1019 and 75 record dependencies from Genesis Field through Resolution and Bandwidth to Persistence. Edges 809 and 1007 connect orientation and relational History to admissible equivalence. Edge 134 links chirality History to configuration space. These are useful for tracing the dependency, with the actual domains given in the source passages.

## Verification boundary

The ER97 handoff manifest and its input digests were checked. The ER96 verification program was run in its default embedded-series mode with the ER91–96 corrections. Its index covers 100 reports and 850 pages. A separate independent check supplied in the handoff also passed. This did not rerun all older programs in extended mode or verify every Git blob by a local full clone. The hashes of linked files in source_map.tsv were computed on the handoff files. The live revision comparison and targeted checks included Gravity (2.16), the maintained GR/QMO and the ER96 manifest and corrections.

The additional calculations in the companion report are mathematical deductions under stated hypotheses. They do not alter the scope of the frozen paper. The closed-edge identity assumes fixed marks, readings, gain and old weights. The example with changed covectors is a component-level nonuniqueness proof only. The reachable native histories and their complete channel law remain to be established.

