# Correction to the pre-resolution checkpoint

**Status of the two numbers.** They were already in the reconstructed H2 calculation as consequences of explicit numerical choices. The previous checkpoint derived the two products correctly. Its statement that no new physical coefficient had been introduced did not explain that the earlier simulation already contained choices without a physical derivation. Treat all its numerical rates, candidate values and replay counts as properties of the specified calculation unless separately proved independent of those settings.

## Direct source chain

At [MK-ULTRA revision b64366b63976](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14) the [reconstructed H2 script](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/gravity-and-er-foam/AERA_r19_ER33_20261227/sources/H2/RUNNER/MK43U_H2_concurrent_traversal_reconstructed.py.txt#L419-L425) defines E by normalizing the sum of the two directed stock flows. In this notation E is a gross exchange profile, not an energy field. The memory m is an adjacency array, not LinkAct or a conserved inventory.

| Stage | Actual read | Status |
|---|---|---|
| R2 flow, lines 402–409 | A common exposure of $3/25$ from T6 multiplies each surface and stock | A separate simulation input. It cancels in normalization at fixed stocks and surface if the range clears the numerical cutoff. |
| R2 adjacency, lines 419–421 | $m_{\rm mid}=(9/10)m_n+(1/10)E_n$ | Literal blend in the reconstructed routine. The number in T2 at pipeline line 71 is equal, but the R routine does not read that T2 field. No source derivation of the R2 blend was found. |
| R3 corridor, lines 423–425 | A separate corridor fraction $11/100$ comes from T3 | Updates the corridor register. It does not multiply the adjacency array here. |
| R4–R6, lines 429–513 | R4 reads the sum of adjacency and corridor memory, R5 chooses and R6 tests survival. The imprint uses $67/100$ and $33/100$ when accepted. | These are distinct aspects of the implementation. No extra adjacency write occurs in these stages. |
| R7 relaxation, lines 515–517 | $m_{n+1}=(9/10)m_{\rm mid}$ | The code uses a literal factor. The [operator contract](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/astraeus-supporting-frameworks/collections/out-845f9bdfef8b5ea09720a1dbcec05a97__8720bb69cde0/MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01/LEDGER/OPERATOR_CONTRACT.json#L20-L39) describes interpreting the T7 dynamic_history_retention entry of $1/10$ as a loss fraction. That interpretation belongs to the reconstruction. |

The pipeline T input and the R stages are different. See the [pipeline input](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/astraeus-supporting-frameworks/collections/out-845f9bdfef8b5ea09720a1dbcec05a97__8720bb69cde0/MK43U_H2_CONCURRENT_ENVIRONMENT_TRAVERSAL_R01/SOURCE_INPUTS/phase3_ready_pipeline.json#L165-L180), the runner's T7 comment at lines 359–362 and its contract at lines 707–739. The runner identifies itself as reconstructed at lines 12–28. The formal pipeline describes stage responsibilities. It does not uniquely determine this implementation.

## Arithmetic and limits

Substitution gives $m_{n+1}=(81/100)m_n+(9/100)E_n$. The two contributions sum to $9/10$ because R7 relaxes the combined record. If both inputs equal one the output is $9/10$. There is no inference of lost physical energy. The real-number calculation uses the exact fractions denoted by the decimal strings, while numerical replay uses floating point. The two products were not selected to get a desired result in this investigation. The examined sources do not determine why those specific blend values must be used, nor do they establish any past motive for selecting them.

Without supplying any physical value, let a denote the fraction of new input and d the fraction retained after mixing. Then $p=d(1-a)$ and $q=da$. Requiring a convex mixture and partial retention only implies $p,q>0$ and $p+q<1$. Conversely every pair in that triangle gives $d=p+q$ and $a=q/(p+q)$. Even equality of the two retention factors would leave a whole family. Neither the writing of a fraction nor a closed list of possible inputs selects its value.

The [matched proof](../memory/retention.md) removes the numerical choices by quantifying over all interior fractions. The [three-reading test](../order/recovery.md) infers the arithmetic of a recorded control. Neither procedure promotes a simulator parameter to a physical constant. See [check_provenance.py](check_provenance.py) and [the complete source list](../sources.csv).
