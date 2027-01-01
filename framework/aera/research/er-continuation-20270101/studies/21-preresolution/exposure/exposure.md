# Which event orders survive in the reconstructed H2 memory?

**Result in a controlled comparison.** The existing H2 update can remember the order of gross exchanges even when no explicit timestamp is supplied. In a fixed embedding, sampling each of the six marks leaves 14 different addressed R4 maps and seven different scalar candidate strengths across the 20 words. Sampling only the end gives one. All the binary survival decisions agree. This is an observable response in a supplied control. No native identification of H2 with a six-site Helicon, LinkAct or a gravitating ER weight is asserted.

## 1. Experiment and assumptions

Use the two [ordered chains](../history/history.md), rebuilt from [all_steps.csv](../input/all_steps.csv). The shell and control channels are those of the two-prefix H2 replay. Here the input columns use sites $(1,5,0)$ and $(2,4,3)$ respectively. This reverses the second contact's column order compared with the two-prefix replay. Each column is exactly one conserved chain of 18 units at every mark. The common surface $(1,1,0)$ exposes only contacts $(1,2)$ and $(5,4)$. The third entry is bookkeeping. The archived kernel normalizes all three together.

At each sampled prefix supply the six continuity levels on copies of the two inputs and run exactly one R cycle. Only the returned environment is passed to the next sample. The branch may exchange continuity on the copies, so this is a test of the existing reader with supplied inputs. It does not generate the input sequence autonomously. The source supplies the update coefficients. The clock, slot assignment, common exposure and controls are explicit diagnostic choices. No extra coefficient is fitted. The separate [matched continuation](../history/history.md) examines repeated cycles after the inputs agree.

Use the reconstructed H2 runner at lines 75–81, 370–451 and 460–533 and the pipeline at lines 87 and 158 in [sources.csv](../sources.csv). The control matrix and masks are specified in [replay_h2.py](../history/replay_h2.py). The formal calculation below uses exact rational versions of the source decimals. The replay compares numerical output at floating-point precision.

## 2. A chronological record without an explicit order argument

At a sampled prefix let $l=C_1+C_2$, $r=C_5+C_4$. R2 adds the two directional amounts. A common positive exposure cancels in normalization because the third slot is zero. The code's small-range cutoff is inactive on these inputs. Therefore

$$
 E=(l,r)/\max(l,r).
$$

The net exchange can vanish while this record changes. Let $m$ be the two returned adjacency entries, omitting the zero reference slot. R2 writes $0.90m+0.10E$. R7 multiplies that by $0.90$. The exact returned update is

$$
 m^+=\rho m+\lambda E,\qquad \rho=81/100,\quad\lambda=9/100 .
$$

Thus given the same earlier environment, reordering equal gross totals can change the result. For successive exposures X then Y versus Y then X, the difference is $\lambda(1-\rho)(Y-X)$. Each later common cycle multiplies this adjacency difference by $\rho$. The effect requires no explicit list of events. This addresses the *order of the presented contexts*. It does not prove the code consults GraphHist.

**Exact recoverability in this family.** The six-site table restricts $E_1,E_2$ to $1,10/13,5/8$, with at least one entry one. Define $d=104(E_1-E_2)$. The possible values are $0,\pm24,\pm39$. Given the initial contrast, the number of samples and the final contrast $m_1-m_2$, the entire sequence of d values is unique in exact arithmetic. Subtracting two proposed readings would give a polynomial vanishing at $81/100$, with integer coefficients of magnitude at most 78. Remove powers of the variable until the constant is nonzero. Multiplication by the denominator to the polynomial degree then forces 81 to divide this nonzero constant, which is impossible. Since the maximum entry is one, each d determines both entries of E. This proof applies to finite records from this alphabet. Finite precision limits recovery, especially of old events. It does not recover different events producing the same exposure stream.

**Matched totals.** In the order $(1,4,3,0,2,5)$ the digits are $(-24,0,24,0,0,0)$. Its half-turn partner $(4,1,0,3,5,2)$ has the opposite sequence. Their exposure multisets agree. From zero environment the first has final adjacency difference

$$
 \lambda(3/13)(\rho^3-\rho^5)>0,
$$

and the other has its negative. Exchanging the two addresses reverses this observation. A readout retaining only a symmetric scalar cannot tell them apart. An address is not a physical rotation.

## 3. What reaches R4?

Let c be the two incoming corridor memories, $N(v)=v/\max v$ with the implicit zero slot. All controls pass the survival test for the nonnegative input sequences here. In fact the active entries have unit recovery, unit vacancy and resistance, and equal chirality, giving zero strain, overload and overconstraint. The R4 candidate K, its recorded weighted strength Z and the returned corridor memory are

$$
 a=0.90m+0.10E,\quad b=0.89c+0.11(1,1),\quad K=\big[(1,1)+N(a+b)\big]/2,
$$
$$
 Z=(K_1^2+K_2^2)/(K_1+K_2),\qquad c^+=0.90(0.67b+0.33K).
$$

The adjacency and corridor records reach R4 before the R5 topology decision. R3's immediate corridor increment reads the common surface. It sees no difference on this control initially. R4 also sees adjacency. Passing R6 permits a subsequent imprint of the differing candidates. This timing does not put the output of R2 before the same R2 input.

| Sampled marks | Distinct returned adjacency contrasts | Distinct addressed K | Distinct scalars Z |
|---|---:|---:|---:|
| End only | 1 | 1 | 1 |
| Second and last | 3 | 3 | 2 |
| Every positive transfer | 6 | 6 | 3 |
| Every mark | 14 | 14 | 7 |

All cases have the same last normalized exchange $(1,1)$. Resetting the environment before that exchange gives K equal to $(1,1)$ in all cases. Reading every mark leaves six two-word collisions. Each exchanges just the last two silent marks after the four transfers. Across all 32 fixed sampling subsets that include mark six, keeping the first four chronological positions is necessary and sufficient for all 14 distinctions. The fifth is then optional. These counts belong to the stated projection. R4 need not retain every difference in other environments. In particular the binary survival decision is constant throughout.

The [exact results](results.csv) include all 80 rows in the four displayed comparisons. [check_exposure.py](check_exposure.py) checks every fixed subset and the positive-transfer protocol. [replay_all.py](replay_all.py) runs the same checks against the pinned H2 implementation, including a memory reset at the last input. It tests 660 schedule and order combinations, 2,320 calls with memory and 660 resets. See the [receipt](receipt.txt). No clock or synchronization with the native ER update is selected by these comparisons.

**Adjacent swaps.** Of the 30 single swaps in [the history test](../history/history.md), the four sampling rules above change the scalar R4 strength for 0, 6, 16 and 24 respectively. Across the six swaps of just the first two donors the corresponding counts are 0, 0, 6 and 6. A contrast under a matched swap does not suffice to decode the donor globally from the scalar. Half-turn partners pool identically. The [activation check](../activation/check_reader.py) verifies the counts.
