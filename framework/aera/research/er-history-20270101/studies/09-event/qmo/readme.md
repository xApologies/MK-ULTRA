# What actually ran in QMO

[replay_qmo.py](replay_qmo.py) invokes three unmodified modules pinned by SHA-256 and listed in [the source ledger](../source/sources.csv). The native run is preserved in [receipt.txt](receipt.txt) and [frame_trace.csv](frame_trace.csv). [check_trace.py](check_trace.py) independently audits those rows without importing repository code.

To repeat the original-code run with an existing local checkout at commit b64366b63976aba49dfb657ad3d87b3bd4ddfe14, run the following from the extracted package, replacing the final path with the repository root.

~~~sh
python3 -I -B qmo/replay_qmo.py /path/to/MK-ULTRA
~~~

Only the three Python modules named in the script are needed under api/gr-qmo/mk43_integration. The adapter verifies their digests before importing them. It does not fetch files or modify the checkout. The default offline package run checks the trace without executing external files.

## Which inputs were supplied?

For this diagnostic only, the source construction is instantiated on a great circle in a round three-sphere with six equally spaced marks. The unit-radius embedding has length $2\pi$. Dividing the metric by $(2\pi)^2$ gives length one by direct integration. It is a normalization of a mathematical test geometry, not a physical scale, a measured ER geometry or recovery of the actual Unit-String. The retained connection is the synchronized flat branch. Boundary is periodic. The assembly is tested in the R2 corridor as a fixed-sector candidate.

The six primitive orientations are the powers of the [derived rational rotation](../assembly/assembly.md). The comparison fixes a common layer with relative index zero and runs both choices of uniform protected sign. It tests a single-successor hypothesis, with one allowed forward phase advance per prescribed mark. The only normalized row on that support has mass one. This is a diagnostic input, not an inferred native kernel. In the unrestricted problem other successors and their actual positive weights must be supplied. A frame-event probability is distinct from the fraction of content transported.

The replay orders donors before relays in one trial and relays before donors in another. Within each role the site number gives a reproducible print order. The calling adapter sets the mark before each invocation. The solver does not choose the mark. No schedule is inferred from the order of the CSV. Both timing conventions leave the zero-debit marks last. Their relative order is unconstrained by this comparison.

## Which results came from the repository?

1. The QMO frame module checks rational rotations, the declared block and positive-successor coverage. Its assembly changes the node at the mark, both directions of the incident connections and the retained ordered History. Other primitive nodes are unchanged. See native_configuration_correspondence.py lines 78–149 and 168–197.
2. The corridor module checks geometry declarations and literal preservation. It returns conditional geometry preservation and explicitly sets native instance verification, normalization verification and source binding to false. See corridor_geometry.py lines 89–131. False in those fields means this evaluator does not certify those propositions. It is not a physical rejection.
3. The lower-level configuration_lift.py checks eight supplied predicates. On a one-candidate row, removing any one gives zero admitted mass and UndefinedLift. The frame wrapper constructs its events with the eight flags true after validating the frame sector. It takes the sector and witnesses as input. Nothing in this wrapper reads an ER activation threshold, evaluates the material X ledger or checks which labels crossed.

The incoming and outgoing **content** columns in the trace are produced independently by this study's phase-pair calculation on the returned primitive states. The recorded amounts are compared afterward. No site amount or saved transfer is passed to the frame evaluator. The run demonstrates implementation compatibility for a declared sector. Reading it as physical authorization would use the assumed admission to prove itself.
