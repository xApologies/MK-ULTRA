# Which fields does the archived R2 actually use?

**Scope.** The MK-ULTRA ER33 archive includes a reconstructed R0–R7 exchange runner for a pair of hydrogen examples. Its lines 12–28 explicitly distinguish it from the lost historical program. The following result applies to that implementation. The six-site Helicon is a comparison, not a claim that its beads are hydrogen or that the archived exposure governs them.

## Two kinds of memory

Read the reconstructed runner at revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14.

- **Preparation can retain earlier effects.** Lines 222–225, 259–289 and 306–350 use adjacency memory in conductivity and update the continuity and shell fields. Changes in these incoming fields can affect a later exchange. A signed phase or ordered move word would need a demonstrated encoding there.
- **Inside run_R the direction of dependence is asymmetric.** At R1, lines 387–400, the surface is a normalized function of the two persistence boundaries, shell fields and fixed environment-admissibility input. The separately computed chirality alignment does not enter that surface. At lines 402–418 the two continuity fields and this surface, with the archived T6 exposure, determine exchange. R2 writes environment memory after exchange at lines 419–421. R3–R7 read or modify that memory for corridor selection, survival and relaxation at lines 423–526. During these cycles only the continuity fields change on the input manifolds. R1 therefore reconstructs the same surface on each pass. No R4–R7 decision feeds back into the next R2 flux inside this loop.
- **Identity is recorded at a different level.** Lines 175–184 name the two manifolds. R0 writes unit identity flags at lines 381–385. On a selected pair R6 sets the ancestry test to true at line 478. R7 writes unit A and B preservation flags at lines 522–523. None of these compares a departing share occurrence with its recipient. An extra field copied with a state is neither read as a gate nor routed to a new owner. The runner does not instantiate the individual Transport, ReReadMap and PathClosure witnesses of r19 (8.5).

## Memory of gross exchange can lose even the direction

Consider a single spatial cell. Denote the incoming continuity fields there by $a,b$, its surface by $s$ and its exposure by $q=(3/25)s$. The factor $3/25$ is the original example's 0.12 from phase3_ready_pipeline.json line 158. Its domain here is only the archived runner. Gross amounts are $qa$ and $qb$. Set $S=a+b$ and $D=a-b$. Direct substitution gives

$$
 S'=S,\qquad D'=(1-2q)D,\qquad
 F_{AB}+F_{BA}=qS,\qquad F_{AB}-F_{BA}=qD .
$$

R2 sends the normalized field of **sums** to adjacency memory. This input is constant across cycles. Holding all non-continuity inputs fixed and keeping $S$ fixed cell by cell leaves the entire memory trajectory and R3–R7 choices unchanged. In particular interchanging $a,b$ reverses the net transfer while preserving this later record. The signed information still exists in the directed R2 observations and fields. It cannot be inferred from these later choices alone.

There is a positive recovery result. Given both output fields and the surface, one recovers $S=S'$ and $D=D'/(1-2q)$ since $1-2q\ge19/25$. Then $a=(S+D)/2$, $b=(S-D)/2$. Thus the **aggregate pair map is invertible in exact arithmetic**. This is algebraic recovery from complete cell data, without any claim of a permitted inverse physical operation. The same calculation cannot recover a permutation of labels that never entered the map.

## Bounds on one and three exchanges

On nonnegative cell inventories totaling eight on the donor, a single gross outflow is at most $8(3/25)=24/25$ displayed units. A scalar eight-to-five pair transfers net at most $3(3/25)=9/25$ units on that step. The requested amount is three displayed units, or $1/12$ of the total 36. These ratios use the six-site comparison, independent of the runner's common ledger denominator. Its recorded inventory offsets use a common initial reference and need not equal one-step fluxes for unequal test inputs.

Even over three cycles on the same pair, the maximum cumulative net export is bounded by

$$
 \sum_r \frac{1-(1-2q_r)^3}{2}(a_r-b_r)
 \le 4[1-(19/25)^3]=2.244096<3.
$$

The inequality drops negative terms and bounds the sum of positive initial differences by eight. It allows different hidden cell profiles on the two sides. For a labeled unit initially entirely on the donor, extending this same linear rule separately to the label carries strictly less than half to the receiver in any finite number of cycles. The archive supplies no such per-label operator. These comparisons rule out this direct interpretation, leaving other R2 realizations open.

## Reproduction

[check_runtime.py](check_runtime.py) runs rational controls with the standard library. [replay_runner.py](replay_runner.py) verifies the SHA-256 digests of the three original files named at its top, parses the runner, and compiles only eight reviewed function definitions. It does not execute any top-level archive setup or simulation. The [receipt](receipt.txt) records this run. From the extracted package with Python and NumPy, use

~~~sh
python3 -I -B runtime/replay_runner.py /path/to/MK-ULTRA
~~~

The archive's own three-cycle ledger has equal positive gross measurements in both directions, zero inventory offsets and evolving corridor memory. The independent two-cell diagnostic uses binary input masks and the stocks eight and five. Changing the incoming environmental memory changed R4 but left R2 amounts unchanged. Disabling the candidate in the relational loop changed survival without changing R2. Renaming labels and appending otherwise unused phase, History and share metadata left the ledger unchanged. Moving the shell support changed the first gross A-to-B fraction from $3/25$ to zero. Swapping the two inventories reversed the net transfer while preserving all R3–R7 metrics and saved spatial snapshots. The binary controls isolate data dependencies. They are not the archived hydrogen dataset or a native six-site realization.
