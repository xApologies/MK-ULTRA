# A necessary pre-firing distinction under the field correspondence

This is a conditional inverse. It uses the [saved synchronized fields](../input/joint_history.csv), the homogeneous unforced D2 comparison of [study 28](https://github.com/xApologies/MK-ULTRA/blob/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc/framework/aera/research/er-continuation-20270101/studies/28-neighbor/dynamics/dynamics.md) and the positive reference branch of [study 27](https://github.com/xApologies/MK-ULTRA/blob/0ec86bfbeb1f7995f6f3039e8e3b6986bcb44ccc/framework/aera/research/er-continuation-20270101/studies/27-silent/response/response.md). The directed ER product has to be bound to the symmetric field weight separately. No physical rate is fitted. The [checker](field.py) uses integer and rational arithmetic and symbolic pairs for the unknown weak amplitude.

## Recovering the effective weights

Write $e$ for the contact between $e$ and $e+1$ modulo six, $g_e=X_e-X_{e+1}$, $X=H/h$, $R_e=r_e/u>0$, $W_e=R_e^2$. The normalization already present is $c_A^2u^2=1/3$. With superscripts denoting the adjacent synchronized cuts, the field equation is

$$
D_j=3(2X_j-X_j^- -X_j^+)=W_jg_j-W_{j-1}g_{j-1}.
$$

For every nonzero gap in the 16 interior layers, precisely one endpoint has its other gap zero. That endpoint fixes $W_e=D_e/g_e$ if $g_{e-1}=0$, or $W_e=-D_{e+1}/g_e$ if $g_{e+1}=0$. All **64** results equal one. This step uses only the field data and equation. At a zero gap that equation alone places no constraint on the local weight.

The second D2 recurrence on each edge is

$$
R^++R^-=(A-yR^2-Cg^2)R,\quad
A-y-9C=1+x,\quad (A-yx^2)x=2,\quad 0<x<1.
$$

Keep the inherited parameters and branch fixed. Every edge has two consecutive interior unit weights, hence two positive unit amplitudes. With $R=1$ and $|g|=3$ the neighboring amplitudes sum to $1+x$. With $R=x$ and $g=0$ they sum to 2. Two consecutive values determine the rest in both directions, as each next unknown has coefficient one. Starting from every available such pair gives the same sequence on cuts 0 through 17. This fixes the 108 weights as 72 unit values at payments and 36 values $x^2$ at zero debit. No cyclic boundary, numerical value of $x$ or choice of arrival was needed. The recurrence is an additional hypothesis for this extension.

Consequently two transports preserving these fields and the fixed D2 assumptions cannot have different synchronized effective weights. The inverse uses later fields as evidence. They are unavailable to an earlier causal decision.

## A distinction that any synchronized ER realization has to make

Suppose on an edge that $a\bar w=u^2W$, the same positive base $\bar w$ applies over time and a synchronized step implements one r19 update. Define $U=u^2/\bar w$. Then $0<U\le1$ is necessary. On the saved record, $a=U$ at every payment and $a=x^2U$ at every quiet contact. The threshold satisfies $\theta_{\rm ER}\le U$ wherever the payment is physical. Zero debit does not prove that $x^2U$ is below threshold.

Here are the only three interior patterns. The local phase is that of the paying or silent site $i=e+1$. Ready refers to the layer's cohort, verified at the actual mark in [the finite calculation](../ancestry/readiness.md). For the synchronized site population, it is already available at the start of that layer under the stated projection.

| Local phase | Ready | $W^-$ | $W$ | $W^+$ | Interior examples |
| --- | ---: | ---: | ---: | ---: | ---: |
| 2 | 5 | 1 | $x^2$ | 1 | 32 |
| 1 | 8 | $x^2$ | 1 | 1 | 32 |
| 0 | 5 | 1 | 1 | $x^2$ | 32 |

There are 30 complete weak–strong–strong–weak segments. In each, the two central payments have the same signed gap and the same current weight, but their successors differ. For example contact 4 carries $5\to4$ at layers 4 and 5. Both gaps are $+3$ and both payments are $1/12$. At layer 4 the ready cohort is eight. At layer 5 it is five. The synchronized field pairs $(X_4,X_5)$ are $(2,-1)$ and $(1,-2)$, so equality of the gap does not imply equality of all local data.

At those two central cuts define $D^{\rm ER}=(1-U)\Gamma^+-U\Gamma^-+\mathcal R$. The first update must return $U$ after clipping and the second must return $x^2U$, strictly inside the interval. Subtraction gives the exact necessary condition

$$
D^{\rm ER}_{\rm first}-D^{\rm ER}_{\rm second}
\ \ge\ U(1-x^2)>0.
$$

For $U<1$ there is equality, since neither output clips. At $U=1$ the first proposal may overshoot. A deterministic law using only the current activation, signed gap, common edge and transfer magnitude fails this test. The contrast is between successive contexts on **one** history. It is distinct from comparing two arrival assignments at a single synchronized gate.

The preceding weight distinguishes the central cuts. So does the number ready, and so do the phase and the two absolute field values. The record cannot identify which of them supplies the response. Replacing any of them by a new coupling would assume the very mechanism at issue. A stringent test keeps the same earlier weight, phase, environment and other rate inputs while varying an admissible occurrence record. If only the one-step physical output changes, the next measured field provides a check. At contact 4, cut 4, $g_5=0$ and $g_4=3$ give $\Delta X_5[5]=\Delta W_4[4]$ when the fields agree through cut 4 and the same unforced equation holds.

With a varying base, equal products can hide a change of activation. With a different clock, intermediate activations can change and rejoin. Without the physical binding the inverse constrains the effective D2 weights only. These are finite identifiability results. They do not settle indefinite nonlinear stability.
