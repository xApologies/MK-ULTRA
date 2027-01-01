# From a choice of continuations to the strength of a bridge

## A controlled change in the next available payment

Use the [projected graph](../input/all_steps.csv) with a fixed starting phase 012012. There are 120 distinct ten-mark prefixes $u$ for which both $u03$ and $u30$ are among the 400 two-round schedules. An example is $u=1043252154$. Both final marks are silent. Every stock sample, paid observation and input to the empty-start H2 observer agrees within each pair. Consequently every H2 array agrees, including those of both neighbors. The phase and the recorded order do change.

| After | Phase | Next mark at 0 | Next mark at 3 |
| --- | --- | --- | --- |
| $u$ | 220220 | Silent | Silent |
| $u0$ | 120220 | Pays $1/12$ | Silent |
| $u3$ | 220120 | Silent | Pays $1/12$ |
| Either completed round | 120120 | Pays $1/12$ | Pays $1/12$ |

These are the unrestricted projected offers. To finish the prescribed second round, each site must be marked once, so only the silent option after $u0$ or $u3$ actually finishes that round. This distinction changes the answer to a probability question.

### A strict comparison without choosing any probabilities

Consider any law on the unrestricted graph that gives positive conditional probability to every offered mark. Let $p,q$ be the chances of paying immediately after $u0,u3$, respectively. On the silent branch, both reach 120120. Write $r,s$ for the respective conditional chances that site 0 pays next after that rejoin. These variables refer to conditional choices on the projected graph. No probability measure, uniformity, source clock or physical value is assigned.

The first positive payment occurs within two marks. The difference between the two chances that its donor is 0 is

$$
D=p+(1-p)r-(1-q)s
  =p(1-r)+qs+r-s.
$$

If the same choice law applies at the rejoined endpoint, $r=s$ and $D=p(1-r)+qr>0$. This holds for **every** full-support law satisfying that endpoint condition. It even holds with arbitrary $r,s$ of full support whenever $p+q\ge1$, since $D=p+q-1+(1-p)r+(1-q)(1-s)$. The expected first positive amount sent by 0 differs by $D/12$ because the sole nonzero amount is $3/36$. This concerns the direction of an upcoming transfer. It does not measure its physical conductance.

Conditional on completing the prescribed round, the difference is just $r-s$. The earlier advantage vanishes for a common endpoint law. An observed post-rejoin difference would require a further distinction readable by the next choice, such as a guard that uses the retained order. The full H2 arrays on these pairs are identical and cannot supply that distinction. The earlier permission contrast coincides with a phase contrast, so this alone does not isolate an influence of History at fixed present state.

### Why eligibility cannot be the only distinction

Assume one activation update per mark, with the update from 10 to 11 determined entirely by the common pre-choice inputs at 10. Both histories then have identical activation at each directed edge at 11. Suppose the two unrestricted payments offered at 11 really are possible at this clock for the identified physical edges. Equation (32.194) requires the $0\to5$ edge to be above or at threshold on the left and $3\to2$ on the right. Equality across the histories for each edge therefore puts **both** edges at or above threshold in **both** histories. Threshold status by itself cannot distinguish the offers. This argument fails if the event selected at 10 also enters the 10-to-11 activation update, if the projected payment is not physically admitted, or if the clocks differ. It never infers a closed link from silence.

A different Bandwidth input observed at 11 could affect the gate at 12. At common prior activation $a$, the exact contrast of the unclipped proposals is

$$
\Delta q=(1-a)\Delta\Gamma^+-a\Delta\Gamma^-+\Delta\mathcal R .
$$

To change the effective strength at common positive base, the two proposals must differ and avoid merging at either clipping endpoint. To change eligibility itself the lower activation must be strictly below threshold while the higher reaches it. Two histories firing at 12 can have unequal activation above threshold. If both histories also reproduce the same synchronized D2 field and the same common-base identification from study 30, its field inverse already fixes their effective strength at this strong cut. A strict, uncompensated change there would violate at least one of those hypotheses.

## What the native normalization permits

**Primitive rows.** Equations (32.464–467) give $A_{ij}=\alpha_{ij}\theta_{ij}\gamma_{ij}$ with nonnegative rows already summing to one. Compare the same source and carrier with fixed $\alpha,\theta$, allowing only the binary $\gamma$ to change. Subtraction of row sums shows that the sum of $\alpha\theta$ over newly enabled entries equals its sum over lost entries. Thus turning off a positive entry alone is impossible as a valid change to this primitive row. The product cannot be renormalized to make the change fit.

**Configuration rows.** Equations (32.380e–f) use a separate normalization after admissibility. Align a common family of disjoint primitive alternatives for the same source state and horizon. Let $m_e$ denote their unchanged primitive masses, including the stated initialization and successive kernel factors. With $F$ the surviving alternatives and $Z_F=\sum_{e\in F}m_e>0$, an aligned event readout $f$ has mean

$$
M_F(f)=\frac{\sum_{e\in F}m_e f(e)}{Z_F}.
$$

The alignment compares continuations, with their retained incoming histories still attached to the respective states. If one row admits extra alternatives $D$ disjoint from $F$ and $Z_D>0$, then

$$
M_{F\cup D}(f)-M_F(f)=
\frac{Z_D}{Z_F+Z_D}\left[M_D(f)-M_F(f)\right].
$$

An added family raises a mean only if its mean is higher than the former mean. A change in the number of witnesses, or in total accepted mass, need not change any particular observable. A change in weights, in the event readout itself, or in how a history is initialized requires the actual two weighted sums anew.

For any two nonempty positive-mass families $F,G$ and a common $0\le f\le1$,

$$
|M_F(f)-M_G(f)|\le
1-\frac{Z_{F\cap G}}{\max(Z_F,Z_G)}.
$$

The shared part of the two probability laws has mass $Z_{F\cap G}/\max(Z_F,Z_G)$, by taking the smaller normalized mass at each alternative. It cancels in the difference. The unmatched part on either side has exactly the remaining mass, proving the bound. An indicator of the alternatives with larger normalized mass in the first law attains it. This bounds possible discrimination at the event level. Combining events into destination classes can only reduce discrimination.

In the study 30 fixed-frame sector, each primitive row has a sole positive successor of mass one. The [checker](check_strength.py) runs the pinned QMO evaluator with its Bandwidth guard allowed and disallowed in separate controls. Allowing it gives the same unit row. Blocking it makes the lift undefined. A zero strength, a self-loop, a second path or an alternative marking law cannot be inferred from that exception. The projected site menu is external to this marked-site kernel.

## A conditional survival criterion

One possible test applies **only if** the physical opening and closure propensities are independently shown to be normalized masses of disjoint event classes in the same row. This identification does not follow from the presence of the nucleation and closing symbols in (32.195). On those assumptions, take the effect of opening, closure and the remainder to be $1,0,a$ respectively. Their mean is exactly $a+(1-a)\Gamma^+-a\Gamma^-$. With equal prior $a$ and equal additive forcing, the displayed bound therefore also bounds the difference in successor activations because clipping cannot increase a distance. Multiply by the common positive base for the strength bound. The bound need not be attained by that specific readout.

For all later steps having common evaluated rates and additive forcing across the two histories, set $h_n=1-\Gamma_n^+-\Gamma_n^-$. Under the disjoint normalized hypothesis this is the remaining probability. Before clipping each activation difference is multiplied by $h_n$. A nonzero contrast survives through the last pre-firing update exactly when every such $h_n$ is positive and the two proposed outputs never both clip to the same endpoint. Its magnitude is bounded by the initial contrast times the product of those $h_n$. This is a finite conditional test. It determines neither the actual rates nor indefinite nonlinear stability.

## Reproduction and source scope

Run the checker directly with Python 3.12. A local MK-ULTRA repository root as the first argument also runs the QMO controls. The Boolean vertices in the algebra check certify identities by multi-affine interpolation. They are not physical activation settings.

- r19 C17, equations (32.183–196), (32.380e–f), (32.464–467).
- GR QMO canonical text, lines 65758–65766, 65928–65944, 66262–66276. The block and stepwise conditionings are different constructions. The first-payer calculation uses conditional probabilities under a single specified joint law.
- GR QMO configuration_lift.py, lines 26–50 and 66–117. The test changes a guard externally to establish the evaluator's behavior. It does not claim that the inherited History actually changes the guard.
