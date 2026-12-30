# ASTRAEUS Dark-Matter Wind Tunnel E059
## Late Adjacency-Memory Register Lineage Across R3 / R5 / R7

**Status:** CLOSED — SOURCE LINEAGE / GATE RESULT  
**Parent:** E058  
**New physics traversal:** NO  
**Observation-only instrumentation:** YES  
**Parent promotions:** 0  
**Physical dark matter:** NOT ESTABLISHED  
**Readable gravity:** NOT PROMOTED

## 1. Question

E058 located the tiny E13/E14 tree-invisible Oxygen residue in the stored ER-environment memory state, dominated by `adj_memory`.

E059 asks a narrower source question:

> Which declared pipeline stages actually write that adjacency-memory register, and can its lineage be traced through R3, R5 and R7 without inventing a missing `History -> ER-incidence` selector?

## 2. Plain-language answer

The late adjacency-memory tail is **not created at R5**.

The reconstructed source lineage is:

```text
Pipeline 1 T1-T6       direct adjacency-memory writes
        ↓
Pipeline 2 R2          direct exchange-driven adjacency write
        ↓
R3                     writes corridor memory, not adjacency memory
        ↓
R4                     reads adjacency+corridor as context
        ↓
R5                     selects topology; does not write environment memory
        ↓
R6                     writes corridor/persistent memory only
        ↓
R7                     uniformly relaxes adjacency memory by ×0.90
```

So the residue is best typed as a **carried environment register** whose value is maintained by the complete driven History map and attenuated during R7 relaxation.

## 3. Source-defined direct adjacency writers

The exact reconstructed operational formulas contain direct `adj_memory` writes at:

- T1: chirality-admissibility imprint;
- T2: local adjacency/boundary routing;
- T3: propagation reinforcement coupled to corridor memory;
- T4: persistence-boundary imprint;
- T5: continuity-gradient / persistence-boundary update;
- T6: stabilized corridor/boundary update;
- T7: uniform 10% relaxation;
- R2: exchange-map write;
- R7: uniform 10% relaxation.

R3, R5 and R6 do **not** directly write `adj_memory` in the reconstructed R-stack.

## 4. What R3 actually does

R3 is persistent coupling ecology. In the source runner it updates:

`corridor_memory <- (1-m) corridor_memory + m surface`

and leaves `adj_memory` unchanged at that stage.

R3 can still matter **indirectly** because the updated corridor memory enters the R4 environment context together with adjacency memory. That is influence through a later read, not a direct adjacency-register write.

## 5. What R5 actually does

R5 is ordered topology resolution. It consumes the R4 candidate ecology and evaluates recoverability, bandwidth, strain, chirality burden and ancestry.

Its outputs are topology-selection records and an ordered transformation trace. In the reconstructed R-stack, R5 does not mutate the environment memory arrays.

Therefore the E13/E14 adjacency residue is not an "R5 collapse residue" in the source-defined register sense.

## 6. What R7 actually does

R7 applies the source-reconstructed environmental relaxation:

`E -> 0.90 E`

fieldwise to `chi`, `adj_memory`, `corridor_memory`, and `persistent_memory`.

For every audited late write/cycle, the measured adjacency scaling error was at numerical zero.

R7 therefore **preserves the current adjacency pattern while shrinking its amplitude**. It does not originate that pattern.

## 7. Observation-only stage instrumentation

E059 regenerated the E0-E16 History orbit in float64 using the same source equations and added snapshots only. The archived E043 float32 states were reproduced with maximum absolute difference:

`2.980229085736e-08`

No source operator was changed.

Across the E13→E14, E14→E15 and E15→E16 writes:

- R3 adjacency delta = 0 at every cycle;
- R5 adjacency delta = 0 at every cycle;
- R7 obeys exact `0.90 × pre-R7 adjacency`;
- R2 has a nonzero adjacency write.

All **31/31** E059 audit tests pass.

## 8. The important negative result

The hoped-for chain:

`R3 -> R5 -> R7 -> adjacency tail`

is not source-defined as a direct register lineage.

The safer lineage is:

`T-stack + R2 driven adjacency writes -> R4 contextual read -> R5 topology selection -> R7 relaxation`.

This is a useful pruning result because it prevents us from assigning the tail to the wrong domain merely because R5 is the visually dramatic topology-resolution stage.

## 9. Guardrail

E059 does not recover the still-missing `History -> ER-incidence` selector and does not infer a mote-neighbor graph. It does not introduce holonomy. It does not promote physical dark matter or readable gravity.

## 10. Ruling

**The E13/E14 adjacency-memory tail is a carried ER-environment register, not an R5-created object.**

The next question is whether the source-defined writes and R7 relaxation form the balance that maintains the driven fixed environment `E*`.
