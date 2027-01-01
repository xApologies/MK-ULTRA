# Which bridge measurements could distinguish the two passages?

The silent exchange occurs between synchronized cuts 1 and 2 of each six-round block, after 9 versus 45 completed marks. The states agree again after 10 versus 46. At cut 2 (absolute cuts 2 and 8), address 0 is about to send to 5. Use edge index 5 for this undirected contact and use the same directed $0\to5$ activation whenever testing that candidate correspondence. All differences below compare aligned passages. Matching visible endpoints does not imply that the retained event words, hidden inputs or actual activations match.

**Result.** The saved fields force the same two successive strong weights in the homogeneous D2 comparison. The earlier weak state is then fixed too. An order-sensitive activation would need to show a discrepancy against this control or leave the effective weight unchanged. The r19 update can remember an earlier contrast under precise conditions, but the earlier contrast has to enter one of its arguments.

## What r19 could retain or erase

Write each discrete proposal at a specified context as

$$
T(a)=\operatorname{clip}_{[0,1]}(m a+b),\qquad
m=1-\Gamma^+-\Gamma^-,\quad b=\Gamma^++\mathcal R.
$$

Here $\mathcal R$ denotes the existing reconnection term. Starting at the same activation $a$, the difference of the two raw proposals is exactly

$$
(1-a)\Delta\Gamma^+-a\Delta\Gamma^-+\Delta\mathcal R .
$$

Even changed propensities can cancel. The resulting activations differ exactly when the raw proposals are distinct, their larger value exceeds zero and their smaller value is below one. This includes saturation.

For each following step with **the same evaluated** $m,b$ for both passages, a nonzero difference survives precisely when $m\ne0$ and the two raw proposals pass that same interval test. In the absence of clipping the contrast multiplies by $m$ at each step. In particular $\Gamma^++\Gamma^-=1$ erases the earlier activation difference in one common step. An independently read event word could still distinguish the two later.

There is a second possible test when two individually evaluated contexts $P,Q$ actually recur unchanged in reverse order. Without clipping at either step,

$$
T_Q T_P(a)-T_P T_Q(a)=(1-m_P)b_Q-(1-m_Q)b_P.
$$

Thus two updates with the same fixed activation commute, even at different relaxation rates in the unclipped case. For the actual walk only one intermediate snapshot differs. Its projected marks are **not** established as separate activation updates. If updates occur only at the common cuts and all evaluated inputs agree there, induction gives equality for a common starting activation. The formulas specify what to measure if either the event word is an input or there are intermediate updates. They assign no rates to marks.

## Held-out test on the six-cycle

Let $X=H/h$, $R=r/u>0$, $W_j=R_j^2$ (dimensionless), $g_j=X_j-X_{j+1}$. Use the prior homogeneous positive reference with $c_A^2u^2=1/3$ and fixed units. A superscript $+$ or $-$ denotes the adjacent synchronized cut. The unforced field equation reads

$$
3(2X_j-X_j^--X_j^+)=W_jg_j-W_{j-1}g_{j-1}.
$$

On the [saved rows](../input/joint_history.csv), $g_5[1,2,3]=(0,3,3)$, $g_0[2]=g_4[3]=0$. No strength on a neighboring edge has to be estimated. Site 0 at cut 2 and site 5 at cut 3 give

$$
\begin{aligned}
W_5[2]&=X_0[1]+X_0[3]-2X_0[2]=1,\\
W_5[3]&=2X_5[3]-X_5[2]-X_5[4]=1 .
\end{aligned}
$$

With field agreement through cut 3 only, the first equality is fixed and the second line predicts $\Delta X_5[4]=-\Delta W_5[3]$. Thus the saved cut 4 tests a subsequent strength contrast. It cannot serve as an input to the earlier decision.

The symmetric split of the wave balance in units of $h^2$ gives the graph-work term $G_j=(W_j-W_j^-)g_j^-g_j/6$ and site residual $S_j=(G_j+G_{j-1})/2$. The factor $1/6$ is half the reference wave coefficient. The identity follows from multiplying the field recurrence by $(X^+-X^-)/2$ and differencing the adjacent cross products in (2.7). Consequently

$$
G_5[1]=G_5[2]=0,\qquad
S_0[3]=S_5[3]=\tfrac34(W_5[3]-W_5[2]).
$$

The adjacent edge contributions vanish separately at cut 3. This graph-work diagnostic is blind at the exchange and the next opening. A difference afterward would reflect an already changed strength. This says nothing about an independent earlier measurement of the motion of $r$.

For a common fixed base $\bar w>0$, **if** $a\bar w=u^2W_5$, set $U=u^2/\bar w$. At cut 2 we must have $a=U\le1$. Let $D=\Gamma^+(1-U)-\Gamma^-U+\mathcal R$ there. For interior outputs and the same fields through cut 3,

$$
\Delta D=U\Delta W_5[3]=-U\Delta X_5[4]=\tfrac{4U}{3}\Delta S_5[3].
$$

On the full control both proposals require $D=0$ for $0<U<1$, or $D\ge0$ for $U=1$. Above-threshold firing alone implies neither conclusion. With changing bases compare actual products instead. The directed-to-undirected identification and eligibility need independent verification.

## Could different weak states explain a different output?

On this edge drop its subscript. In D2 write $R^+=(A-yR^2-Cg^2)R-R^-$ with $A=2+\nu r_*^2/I$, $y=\nu u^2/I>0$, $C=c_A^2h^2/I$. The reference sequence $(1,x,1,1)$ at cuts 0 through 3, $0<x<1$, gives $A=2/x+yx^2$ and $A-y-9C=1+x$. When fields agree through 3, $R[2]=1$ and

$$
R[3]=1+x-R[1].
$$

A contrast here must already have existed at cut 1, **before** the silent exchange. With the saved cut 4, $R[3]=1$ and therefore $R[1]=x$, $R[0]=1$. More generally the same two full D2 initial slices determine the same future by iteration, irrespective of the projected order.

For a control with $R[0]=R[2]=1$ and the fourth field cut withheld, a possible different positive $z=R[1]$ is sharply constrained:

$$
x((A-yz^2)z-2)=(x-z)(xy z^2+x^2y z-2)=0.
$$

Besides $x$, the only positive candidate is $z=x(\sqrt{1+8/(x^3y)}-1)/2$, coincident with $x$ when $x^3y=1$. For $x^3y>1$ it is smaller than $x$ and hence demands $R[3]>1$. The fixed-base comparison then also requires $U\le(1+x-z)^{-2}$. This is a local necessary test. A compatible earlier History, positive branch and admitted event are additional conditions.

## Separate binary specification

r19 also discusses a two-state process at fixed context. For the conditional experiment of sequential fixed contexts with positive rates $\lambda^\pm$ and durations $\tau$, the probability of being on evolves as $p'= \lambda^+(1-p)-\lambda^-p$. Thus $p\mapsto q+d(p-q)$, with $q=\lambda^+/(\lambda^++\lambda^-)$, $d=\exp[-(\lambda^++\lambda^-)\tau]$. Two successive contexts in opposite orders give

$$
p_{PQ}-p_{QP}=(1-d_P)(1-d_Q)(q_Q-q_P).
$$

A common finite suffix multiplies a difference by its positive decay factors. Different rates with identical stationary fractions give zero order contrast in this experiment. For a single differing interval of equal positive duration, an increased on-rate and decreased off-rate, at least one strict, instead produce strictly greater terminal probability from a common starting probability. Subtract the equations and use the positive integrating factor, since the forcing $(1-p_B)\Delta\lambda^+-p_B\Delta\lambda^-$ is strictly positive in the interior. These are conditional probability results. No physical interval or rate change is established by the marks. If a transfer requires an on-edge in both realizations, the realized binary states agree at firing. At a fixed base the corresponding realized products then agree too.

## Source boundary and reproducibility

Pinned MK-ULTRA revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14.

- [r19 C17, (32.190)–(32.194)](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0032-C17.md#L2561-L2609), [product and clipping](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0032-C17.md#L3186-L3225), [separate binary process and candidate monotonicity](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0032-C17.md#L4652-L4747).
- [Gravity (2.2)–(2.7)](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/r19/edition/chapters/0002-Gravity.md#L38-L106) and [ER–Time Shell §7.1](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/checkpoints/expanded/MKUltra_ER_TimeShell_Integration_v0_1/REPORT.md#L236-L265).
- [QMO scope](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L63307-L63319) classifies the moving local-edge branch as exploratory. [QMO assembly boundary](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L66262-L66276) leaves the history-to-strength assembly incomplete. Neither a specific order readout in the propensities nor universal erasure follows from these statements.
- [Exact checker](check_response.py) uses Python 3, SymPy and the synchronized CSV. It verifies the symbolic identities and control rows. The order comparison, conditional implications and scope are analytic.
