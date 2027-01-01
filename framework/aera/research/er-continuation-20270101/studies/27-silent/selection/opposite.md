# Earlier information at the opposite contact

## Exact ordering result

Use the same conditional H2 observation experiment and symbols as [the selection study](selection.md). Fix the incoming environment and compare all 20 orders of one synchronized round. Consider the decision $0\to5$ just after this round. Its own contact is 5. Its opposite contact is 2. We are comparing the entries in the candidate map of a **single** paired object.

The exceptional order A = 210543 has its silent advance at 0 before the positive mark at 5. On A the six successive normalized gross samples at address 2 are
$$
 E_2^A=(10/13,\ 5/8,\ 5/8,\ 10/13,\ 1,\ 1).
$$
For every other order the components are at least this large, with a strict increase at the third sample. The third reading $5/8$ occurs only for A. One way to see the unique reading is that after these three marks the two high sites must occupy 0 and 5 for the denominator to reach 16 with the numerator at 10. In three moves on the two chains starting with highs at 2 and 5, this requires 2 and 1 to transfer while 5 remains untouched. The only extra mark then is the silence at 0. The [checker](check_opposite.py) verifies all 20 sequences and the shifted result for donor 3.

Every positive write followed by positive retention carries this strict order to the final adjacency memory at 2. The expression for a common linear write and retention is a positively weighted sum of the input differences. No numerical value of either fraction is needed. The same componentwise comparison with at least one strict component holds at 1 and 3.

For the R4 candidate and the surviving corridor record, assume the same incoming environment with address 5 maximal separately in the two incoming memories, including balanced inputs, and the conditions of the selection study. In A, $E_5=1$ at every mark. Its adjacency and corridor entries dominate every corresponding entry in all schedules by induction. In fact the adjacency update preserves that order, the R3 surface is common, and the normalized candidate at address 5 in A is always one. The R6 imprint and R7 common positive relaxations preserve the upper bound. Consequently the R4 denominator $\max_i Z_i$ for A is no smaller than for any alternative. At address 2 the numerator is no larger, and it becomes strictly smaller by the third sample. The resulting lower candidate propagates through the surviving write. Positive retention through the remaining steps preserves a strict contrast. This proof requires active normalization, the stated candidate support, common successful gates and strict positive retention and writes. At fixed inputs it gives a unique minimum at 2 with no estimated response coefficient.

## All two-round controls

As a separate numerical test at the archived H2 settings, use all 20 prefixes from the synchronized base, then each of the 20 second-round orders. Continue each by 054321 to test the delay. Prefixes can leave unequal memories. The following counts come from the verified source functions in [the replay](../replay_log.txt). These are 400 supplied schedules with common continuations. Counts are not probabilities.

- For each of 20 prefixes, the exceptional order has the unique smallest entry on the opposite contact for both possible next donors. This holds for adjacency memory, R4 candidate, returned corridor and persistent memory. The comparison for donor 3 uses its own exceptional order 543210 and reads address 5.
- In the A/B swap, entries 0 through 4 of all four maps are strictly lower in A at the comparison boundary. Entry 5 agrees. Both schedules pass R5 and R6. At 2 the candidate first separates three marks before that boundary. At 5 it separates two marks after the boundary in 7 prefixes and three marks after it in the other 13. The next firing already occurred on the first additional mark.
- Across **unmatched** prefixes the A values do not all fall below the values of all alternatives. A universal numerical cutoff inferred from these records is unjustified. Positive-only sampling also loses the distinction between A and B.

## Consequence for the proposed strength read

The [field calculation](../response/response.md) fixes the dimensionless products of both strong edges. The same calculation shifted by three sites gives
$$
 W_2[2]=X_3[1]+X_3[3]-2X_3[2]=1,\qquad
 W_2[3]=2X_2[3]-X_2[2]-X_2[4]=1 .
$$
This uses the supplied homogeneous unforced D2 correspondence and the observed field sequence. In particular, any claim that the H2 candidate entry at 2 is the sole injective input to this product fails on these paired controls. A strictly increasing dependence of edge 5 on a changed neighboring entry, with nondecreasing dependence on the rest, also fails **if** all other causes and the base are fixed, the mapped positions are correct and the response is unsaturated. Indeed the A map is componentwise below the B map with strict differences off 5, while the required products agree. The same reasoning works for an overall strictly order-preserving projection of either measured map.

The source does not require such a map. The result limits a proposed identification. Neither activation nor its neighboring term is evaluated by ranking H2 slots. An actual sign-changing response, clipping or a varying base must be justified independently.
