# Recovering what passed through selection

## Which History is being tested?

We use the original [108-move projection](input/all_steps.csv) and [synchronized field record](input/joint_history.csv). Each word marks six sites once, including marks with zero debit. The six-slot comparison supplies a snapshot of stocks after each mark to the archived H2 program. It carries forward the environment. Its inputs are six exposed locations and one zero reference, with unit support, matched chirality and the configuration in [the replay](signature/check_signatures.py). Slots are cyclic. Slot 5 pairs sites 5 and 0, with the projected transfer from 0 to 5. All six exposed locations form one R4 map and one selected H2 pair. No separate selection of six native ER bridges is assumed.

An H2 sample, a projected mark and an r19 activation step have different definitions. The comparison does not authorize an identification of these clocks. In particular, the full H2 return at sample twelve is available immediately after the twelfth sample of this probe. An actual firing can use it only if the native update has time to read it.

## Exact inverse of the successful write

Let $A,H,P$ denote returned adjacency, corridor and persistent memory. Primes indicate the next return. Use $J$ for the current R2 adjacency write **before** relaxation and $E$ for the normalized gross sum of both stock flows. The six exposed entries have unit surface. Use only the archived implementation settings

$$
d=9/10,\quad m=11/100,\quad v=1-m,\quad
l=d(67/100),\quad b=d(33/100).
$$

Then $J=d A+(1/10)E$, $A'=dJ$. Write $V=m+vH$, $Z=J+V$, $M=\max_i Z_i$. The reference entry stays zero. R4, successful selection and R7 give

$$
K_i=(1+Z_i/M)/2,\qquad H_i'=lV_i+bK_i,\qquad P_i'=lP_i+bK_i.
$$

These are the operations on the six exposed entries only. The reference and the maximizer fix the candidate normalization exactly. The rejection arm has a different write. The original code uses finite precision. Our equalities are for the corresponding fractions in real arithmetic.

**Result.** Given the two returned arrays $A',H'$ on the full exposed support, both the earlier $H$ and the intervening $K$ are uniquely recoverable. Define

$$
D_i=H_i'+(l/d) A_i'=H_i'+lJ_i .
$$

Substitution gives $D_i=b/2+(l+b/(2M)) Z_i$. The same positive slope applies to all slots, so the maximum is preserved, ties included. Consequently

$$
M=\frac{\max D-b}{l},\qquad
Z_i=M\,\frac{D_i-b/2}{\max D-b/2},\qquad
H_i=\frac{Z_i-A_i'/d-m}{v}.
$$

Substitution into the forward equation verifies the inverse. There is no free coefficient. The maximum is positive and the denominator is strictly positive on this support. Also $P=(P'-bK)/l$ if $P'$ is supplied. Inverting the prior adjacency itself needs the exchange input. This is recovery of numerical records conditional on the accepted branch. It neither reconstructs a unique event word nor establishes ancestry, orientation or the native identity of any share.

**Reader requirement.** Local values of both returned arrays and their common maximum of D suffice for this inversion. A reader of a single local entry has no general right to the maximum. The same distinction applies to the present candidate and the history slot in r19. A global maximum here is a shared calculation in a supplied array. It does not demonstrate propagation across the ring.

## A strictly positive contribution from the survival branch

For the same R3 input and candidate, the two source formulas give

$$
H'_{\rm pass}=lV+bK,\qquad H'_{\rm fail}=d^2V,\qquad
I=H'_{\rm pass}-H'_{\rm fail}=\frac{9}{1000}(33K-23V).
$$

This compares the two formulas. The actual gates select only one of them on any given input. Since $0\le E_i\le1$, the empty-start recurrence $J_{\rm next}=d^2 J+E_{\rm next}/10$ gives $0\le J_i\le10/19$. With $0\le V_i\le1$, $M\le29/19$. Thus $K_i\ge(1+19V_i/29)/2$. The resulting affine lower bound for $I$ is decreasing in $V_i$. Evaluating it at one gives

$$
I_i\ge\frac{9}{1000}\left(33\frac{24}{29}-23\right)=\frac9{232}>0.
$$

This is a lower bound in the archived unit-support calculation. It is neither a physical constant nor a lower bound on a contrast between two successful histories.

For both P/Q and X/Y the first member has smaller incoming $V_5$ but larger $K_5$. Its $I_5$ is strictly larger. In P/Q the increased survival contribution falls short of the inherited deficit $-d^2\Delta V_5$. In X/Y it exceeds that deficit. This accounts for the opposite signs of the returned corridor contrast even though both candidate contrasts are positive.

## Exhaustive two-round control

[The exact checker](checks/check_memory.py) generates all 20 first-round and 20 second-round orders allowed by the saved graph with each site marked once per round. It verifies the symbolic inverse and encloses all 4,800 samples by outward rational bounds. The inverse intervals intersect the previous enclosures and have width below $2^{-105}$ in this test. That number specifies a numerical check only. More than one word can prepare the same record.

| Unique maximizing contact at sample 12 | 0 | 2 | 3 | 5 |
| --- | ---: | ---: | ---: | ---: |
| Number of two-round words | 42 | 158 | 42 | 158 |

Among words with contact 5 maximal, the search certifies 22 unordered pairs differing at exactly two mark positions and sharing all paid observations, the two endpoint stocks and the normalized local input throughout, yet with separated final $H_5'$. For example, **105432 251403** and **105432 251043** both give $K_5=1$, with a larger returned corridor value in the first. The ordering is strictly certified by separated rational intervals. A reader using only the candidate, local adjacency, final stocks and survival flag cannot recover the corridor amplitude on these pairs.

These projected comparisons supply no new physical coefficient or admissible restart. See [the three-sign test](signature/signature.md) and [four-channel analysis](CHANNELS.md).
