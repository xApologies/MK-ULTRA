# What can occupy the history entry?

## Define the comparison before choosing a readout

[Equation (32.277)](https://github.com/xApologies/MK-ULTRA/blob/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc/framework/aera/r19/edition/chapters/0032-C17.md#L3690-L3714) leaves $H_{\rm hist}(p)$ open. It requires supplied data at the three-sphere address $p$ and invariance under its declared changes of presentation. A subscript 5 on a numerical array is insufficient to specify that address.

Work conditionally on a marked carrier at a particular cut with an identified directed occurrence $0\to5$. Contact $j$ joins $j$ and $j+1$ modulo six. The turning contact is 5, its opposite 2, its neighbor on the donor side 0 and its neighbor on the receiving side 4. The mark, direction, starting phase, History and incidence must travel together under renaming. The signed test below compares contacts by their roles. With the marked structure fixed, the two equations $G_j=C_j+C_{j+1}$ and $E_j=G_j/\max_i G_i$ and all slotwise operations commute with consistent cyclic renaming. Reversing the directed occurrence can change the question. An unmarked half-turn exchanges the opposite contacts. Typed chirality transport in (7.9) does not supply an extra invariant scalar.

Use the [projected moves](../input/all_steps.csv) from phase 012012 and stocks $(5,8,5,5,8,5)/36$. A digit records a marked site. A positive debit sends $3/36$ one site back. Every digit also advances a phase, even for zero debit. The 20 admissible first rounds marking each site once interleave chains 105 and 432. The last member of each chain is silent. The 20 second rounds similarly interleave 210 and 543. All 400 words have eight payments, already completed by mark 11. All finish at 120120 with a positive move from 0 to 5 available. No physical clock, shape change or phase-to-address map is inferred.

Three comparisons must be distinguished.

1. Keeping the full marked word allows silent changes of phase to matter. A genuine identity wait adds no operation to the observer.
2. Keeping the paid word identifies schedules with the same ordered payers, debits and stocks after each payment. Omission of selected zero-debit samples from the observer is an additional test. The underlying projected phases still advance.
3. Identifying independent disjoint payments as well would erase the precedence tested here. This is a different equivalence. The [swap analysis](../presentation/swaps.md) separates the cases.

## A sign proof at the first return

All 6 exposed slots have unit support and a separate zero reference. The environment starts empty. The projected stocks are supplied anew at each recorded sample and the environment persists. The archived H2 specialization on the surviving branch is

$$
J'=\frac{81}{100}J+\frac{E}{10},\quad V=\frac{11+89H}{100},\quad
Z=J'+V,\quad K=\frac{1+Z/\max Z}{2},\quad
H'=\frac{603V+297K}{1000},\qquad P'=\frac{603P+297K}{1000}.
$$

$J$ is the R2 adjacency write before R7 relaxation. Its stored version is $9J/10$. $K$ is the R4 candidate, $H$ the returned corridor and $P$ the separate persistent array. None of these symbols names the native $H_{\rm hist}$ by definition. The fractions reproduce the archived settings only. In particular the two factors of $9/10$ in the carried adjacency come from R7 and R2. R3 retains $89/100$, and R7 multiplies the selected mixture $(67/100,33/100)$ by $9/10$. These are not new physical parameters.

Define the following observable at the end of the **first** round.

$$
I_5=\operatorname{sgn}(H_5-H_2)=
\begin{cases}
+1&\text{if 1 paid before 4},\\
-1&\text{if 4 paid before 1}.
\end{cases}
$$

**Proof.** Both gross sums start at $10/36$. Donor 1 raises $G_5$ to $13/36$ and donor 4 raises $G_2$ to $13/36$. The remaining two payments are internal to these sums. Each gross stays at its higher value once raised. If 1 pays first, the first normalized difference $E_5-E_2$ is strictly positive and every subsequent difference through the first cut is nonnegative. The denominator is positive and common to both. Equal initial registers and the positive, persistent adjacency update make $J'_5-J'_2$ strictly positive. If the old corridor difference is nonnegative, then so is $V_5-V_2$. Thus $Z_5>Z_2$ and $K_5>K_2$ since the common maximum is positive. The returned difference is strictly positive by induction. Exchange the roles for the other order. This uses only positivity, a common increasing normalization, a surviving branch and symmetric initial data. Any finite omission or repetition of silent samples, keeping every payment in order, preserves this proof. The first payment itself must be observed.

This realizes $1-2T_5$ for the earlier [study 20 precedence test](https://github.com/xApologies/MK-ULTRA/blob/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc/framework/aera/research/er-continuation-20270101/studies/20-activation/occurrence/history.md). The signs encode order only. They set neither the sign of an energy nor a rate. By the second round the simple opposite-contact sign can change. Retaining the first sign in the ledger would need a supplied append and a later read.

## Recovery at the later cut

Let $\pi(w)$ be the ordered positive-payment record of a projected word. For a chosen set of contacts, collect all possible returned readings $S_d$ of each paid word $d$. The paid word determines all post-payment stocks and debits on this graph from the fixed initial stocks. The decoder is the partial function

$$
D(x)=d\quad\text{when}\quad \{q:x\in S_q\}=\{d\}.
$$

It has no prescription on unseen or ambiguous values. The sets are constructed **without** fitting a gain or a distance threshold. A reading that belongs to two paid words forces the same invariant label on those words. Connect every such pair. Equality propagates along paths, and assigning a distinct label to each component attains the finest possible common label. This proves the test for exact distinguishability. An invariant of a presentation may be computed from readings that themselves vary with that presentation.

[Exact enumeration](check_classes.py) gives these counts of common labels at the nominal cut after mark 11. “Optional” allows any subset of the silent observations to be omitted while fixing all payments. The count is bounded by the 36 distinct paid words.

| Returned contacts | All marks | Optional | Distinct optional readings |
| --- | ---: | ---: | ---: |
| Turning 5 | 32 | 30 | 448 |
| Donor neighbor 0 | 36 | 32 | 504 |
| Receiving neighbor 4 | 34 | 33 | 540 |
| Turning 5 and opposite 2 | 32 | 30 | 508 |
| Neighbors 0 and 4 | 36 | 35 | 561 |
| Turning 5 and donor neighbor 0 | 36 | 36 | 563 |
| Turning 5 and receiving neighbor 4 | 36 | 36 | 610 |

The two adjacent pairs each separate all six paid words at mark 6 and all 36 at marks 11 and 12, including optional samples. No single returned contact is sufficient at 11 in the optional family. For the two adjacent choices, the constructed decoder therefore supplies $\pi(w)$ on this domain. In a presentation that keeps this order and binds the pair to $p$, this is a candidate value of $H_{\rm hist}(p)$, with the first payer as a coarser alternative. The pair is minimal among raw corridor entries for this test. It is unnecessary for the first-payer bit alone. Even $H_5$ separates the two first payers by an exact finite lookup at 11. Neither an interpolation off these observations nor a universal noise tolerance follows.

For example, with all marks the four double classes at contact 5 pair $a\,03\,b$ with $a\,30\,b$ for $a\in\{14,41\}$ and $b\in\{2154,5421\}$. The other 28 classes are singletons. Using just the R4 candidate at 5 leaves 19 classes, some of which mix first donors. Separately, the raw $H_5$ varies within 32 of the 36 paid words, as proved in the swap analysis. That count concerns within-word variation. The 32 common labels count collisions between words.

## Why a monotone read can still fail

For each fixed choice of which coordinates increase or decrease the output, direct an arrow $d\to e$ whenever one attained pair for $d$ is coordinatewise below some pair for $e$ in that order. A scalar response that depends only on the paid word and is monotone in those coordinates must satisfy $f(d)\le f(e)$. A path forces the same inequality. A directed cycle forces equality. Reversing both signs just reverses every arrow.

With the optional samples at 11, either adjacent pair gives **one strongly connected component containing all 36 words**, for both equal and opposite coordinate directions. The same holds at 12. Thus every such scalar is constant there. With every mark sampled there are several components, but each choice of pair and directions still forces equality on at least one pair of words with different first payers. This excludes a monotone separation of the first payer under that invariance requirement. This does not assume that an actual ER reader must be monotone. It leaves open a reader of typed order, a different support, other supplied inputs, or a native presentation in which silent phases carry physical content.

[Class table](classes.csv) uses the first member of a label as its representative. [Support table](support.csv) lists slots as digits, for example 50 means contacts 5 and 0. The [verification log](../verification.txt) includes the sizes of all monotone components.

## Independent algebra check for the adjacency register

On the 108-row graph the normalized gross readings are exactly $1,10/13,5/8,13/16$. Their least common denominator is 208. In the zero-start rational recurrence set $X=2080J_5$. Then $X'=(81/100)X+d$, where $d$ is one of $130,160,169,208$. The rescaling clears the archived denominator and the input denominator. It adds no parameter to the dynamics.

Two finite prefixes with equal $X'$ must have the same last digit. Indeed their digit difference is $81/100$ times the difference of their predecessor values, which have denominators dividing powers of 100. As 81 is coprime to 100, the integer difference must be a multiple of 81. Its magnitude is at most $208-130=78$. Hence it vanishes. Recover the predecessor and repeat. All digits are positive, so the empty prefix is the unique zero. Thus the exact local adjacency value recovers its finite normalized exposure sequence, including its first value $1$ or $10/13$. This does not recover the marked word from one adjacency slot. The proof requires exact arithmetic and the specified empty start. Finite precision eventually loses old distinctions.

The [independent checker](check_order.py) tests this inversion at three cuts of all 400 words. This also explains why a first-payment swap alone cannot isolate corridor from adjacency. An isolated response claim needs an additional control.
