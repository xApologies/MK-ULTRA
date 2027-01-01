# Where an R5 decision can affect a later transfer

**Result.** In the reconstructed H2 runner a decision at R5 can change the returned environment through R6. It cannot change R2 anywhere in the same call, including later cycles. A fresh preparation through the E043 extension is different. It reads the returned memory while initializing new component states. In that comparison, earlier order can change the next R1 exposure and the ratio of gross R2 exchange to available stock. A sufficient inequality below uses no assigned blend or response coefficient.

## 1. The exact obstruction inside one R call

At one cell let the two inventories be $x,y$, surface $s$, and $k$ the existing coupling-interface exposure times $s$. The T inputs are fixed. At every R cycle the same persistence and shells yield the same surface. Both directions of R2 are evaluated before either stock is changed.

$$
 F_{AB}=kx,\quad F_{BA}=ky,\qquad
 x'+y'=x+y,\qquad x'-y'=(1-2k)(x-y).
$$

For positive total stock,

$$
 \frac{F_{AB}+F_{BA}}{x+y}=k .
$$

This is a cellwise ratio, not a normalization over all sites. At a nonzero gap, $(F_{AB}-F_{BA})/(x-y)$ gives the same result. Even at zero gap the gross observation can measure k. Neither expression assumes that k equals a physical ER weight. The normalized exchange map uses fixed total stocks and fixed surfaces, so it also repeats within a call.

There is no input from the environment to these R1 surfaces or R2 exchanges. R5 selects a corridor on the supplied R4 data. R6 checks survival. The variable final_edge controls which corridor and persistent memory updates are made. R7 relaxes the environment and records the flag. The following R cycle can use that memory in R4. It does not feed the flag into R2. This proof is independent of the numerical memory coefficients and of the particular flags.

**Attempted activation gate.** With the pair source disabled, the reconstructed R4 candidate vanishes. R5 and R6 reject, yet positive R2 transfers still occur in the next cycle on exposed occupied cells. On the common third-prefix input even a single exposed cell can have a nonzero signed exchange. Thus if one interprets this transfer as the current in (32.194), treating the earlier survivor flag as its necessary activation gate fails. The same conclusion holds if the survivor is used retrospectively for the current calculation. The failure is in that proposed identification. A corridor can be distinct from a transient exchanging link.

## 2. A fresh preparation that can read the stored difference

Use the previous three-cell diagnostic. In slot order $(1,2),(4,5),(0,3)$ the shell and closure masks are $(1,1,0)$. The third slot balances inventory and supplies a zero reference at the initial read. The low and high histories have prefixes $(4,1)$ and $(4,3)$ followed by a common third-mark inventory $(8,5,8,5,5,5)$ in ring order. After one prefix call in each branch pass the common third-mark inventory and each returned environment to the runner. Within this matched call all R1 surfaces and R2 exchanges agree in the two histories. Both corridors survive. At its exit compare one **new** E043 preparation per environment. Use the prior inventory $(5,8,5)$ for each fresh copy, the same shell and closure masks, unit source sign, the previous unit test channels, unit core and chirality admissibility and a uniform unit ER tensor. The two latter choices complete the T inputs for a spatially homogeneous control. No source coefficient is changed. The correspondence of slots and the decision to restart are test assumptions. The original run_T creates a fresh zero environment. E043 explicitly permits inheritance.

The fresh preparation initializes two equal components in each branch. Its T1–T6 updates treat those copies identically. Consequently the two directed amounts remain equal in each fresh run. A change in gross exchange or in k does not create net transfer between the twins.

## 3. Symbolic condition for a change of effective exchange on restart

Number the three strip cells 0, 1, 2. Differences below are low-history minus high-history. Let $N$ denote subtraction of the spatial minimum and division by the range. Use the nondegenerate branch, away from numerical cutoffs and clipping of the active conductivity response. The following are sufficient conditions. They do not select any particular rates.

* At T2 let the normalized continuity boundary be $G=(0,1/2,1)$ in both branches. This follows on the three-cell open strip when the left absolute difference is smaller than the right, since the center boundary value is their mean. Require the same normalized boundary for the T4/T5 persistence term. This holds here because the first two persistence entries agree and exceed the last.
* Let the T3 corridor after its update be $(p,t,0)$ with common p and $1/2<t_H<t_L\le p<1$. These are conditions on the returned histories after the fresh prototype has been included. The initial adjacency and chirality records also enter the T computation. No isolated dependence on corridor memory is assumed in the two-history comparison.
* Write the T4 adjacency difference as $(0,u,-v)$, $u>0$, $v\ge0$. This can be tested directly before T5. The normalized entry contributing to both T3 and T5 is

$$
 N(G+(p,t,0))=(0,1,J(t)),\qquad
 J(t)=\frac{1-p}{1/2+t-p}.
$$

Thus $J(t_H)>J(t_L)$. With T5 continuity-gradient fraction $0\le r<1$, the T5 adjacency difference is $(0,U,-V)$ where

$$
 U=(1-r)u,\qquad V=(1-r)v+r[J(t_H)-J(t_L)].
$$

In particular $V/U\ge v/u$. Let a be the T5 right-edge shell mixing fraction, and b,c the T6 left and right fractions respectively. The runner uses a common positive affine conductivity as a function of adjacency on this branch. Edge conductivities are arithmetic means. Hence $\Delta a$ is a positive multiple of $u-v$, and $(\Delta b,\Delta c)$ is a common positive multiple of $(U,U-V)$. All multipliers are inherited from the same stencil and cancel from these sign tests.

Suppose $0<a,b,c<1/3$ in both histories and

$$
 \boxed{\frac{V}{U}<\frac{1-3a_H}{1-2a_H}} .
$$

Then all three mixing differences are positive and $a_H\Delta b<(1-2a_H)\Delta c$. In fact the shell $(1,1,0)$ becomes $(1,1-a,a)$ and then

$$
 f=(1-ab,\quad 1-a+ab-c(1-2a),\quad a+c(1-2a)).
$$

The first entry decreases. The third increases because $\Delta f_2=(1-2c_L)\Delta a+(1-2a_H)\Delta c>0$. The middle decreases since

$$
 \Delta f_1=-(1-b_L-2c_L)\Delta a+a_H\Delta b-(1-2a_H)\Delta c<0.
$$

T7 leaves these shells unchanged. With equal copies in the fresh R1 calculation, each raw surface value is an increasing function of its corresponding shell under common positive geometry inputs and inactive shell clipping. Assume the raw values order as cell 0 lowest, cell 2 intermediate and cell 1 highest in both histories. Then the normalized right reading increases strictly. Indeed $(z_2-z_0)/(z_1-z_0)$ increases when $z_2$ rises and both extremes fall. The fresh right-cell gross ratio k therefore rises for any common positive interface exposure. Total gross exchange depends on stock as well and is checked separately in the numerical replay.

This test concerns the new exposure, not the identity of a previous ER incidence. The strict inequality is sufficient. Failure of the inequality alone would not exclude a changed surface.

## 4. What was tested

[The algebra check](check_gate.py) verifies the stock identities, changes of the two mixing steps and normalization signs using symbols. [The pinned replay](replay_gate.py) executes reviewed functions from the reconstructed runner and E043 with NumPy. See [the receipt](receipt.txt).

- With the R pair source enabled versus disabled, three matched starting inventories each give opposite R5/R6 flags but identical R1/R2 records across three cycles. The disabled branch transfers in both directions.
- For the low input alone, after this switch in the first R pass, use paired E043 restarts with both subsequent pair sources enabled. The input adjacency and environmental chirality coincide. Transplanting only the returned corridor memory between the two environments exchanges their new R1 surfaces. The remaining changed persistence record is insufficient to distinguish these surfaces.
- With the pair enabled throughout, use low versus high followed by each of one through twelve matched cycles. On restart every trial passes the symbolic shell test, with a larger right-slot R1 value and a larger total gross R2 fraction for the low history. Net exchange remains zero. This is a finite implementation check. No test establishes an automatic restart, a physical timescale or a universal choice of the inherited simulation parameters.

## 5. What general ER activation would still need

r19 Nature lines 701–794 and GR QMO lines 66107–66141 give candidate lineage and conditions on the retained geometry. In a separate scored specialization, Formal Foundations (12.92a–b), lines 1223–1236, retains all finite minimizers. With a supplied map from each such candidate to a specified active-link set, a link is forced on only if present in every minimizer, forced off only if absent from their union. An empty candidate family supplies no decision. Neither inclusion gives a numerical activation or base. Across matched histories a strict change in weight is forced only when the permitted products cannot agree, respecting joint admissibility. This is the ER25 distinction between a link decision and rate inference. ER26 and ER27 separate admission, dynamics and weight recovery from supplied responses.

The r19 equation (32.194) requires active status for nonzero transfer. It supplies no converse or equality between the k above and LinkAct times base. A physically informative restart needs a source-supported link occurrence, re-entry rule, actual rate/base evaluation and evidence of coupling to the field. The E043 intake is a concrete candidate for carrying memory forward in a reconstruction. Its fresh component states do not prove the same Helicon persists.

**Source locations.** MK-ULTRA b64366b63976aba49dfb657ad3d87b3bd4ddfe14. ER33 H2 reconstructed runner lines 75–146, 163–226, 370–548 and 707–739. The E043 extension RUN_T_WITH_INHERITED_ENV_EXTENSION.py lines 14–179. The inherited phase3_ready_pipeline.json lines 56, 71, 86–87, 104, 127–129 and 153–158. See also 0032-C17.md lines 2520–2602, N-Nature.md, 0012-FormalFoundations.md, the GR QMO canonical text as cited above and ER17-33.md lines 37–47. The optional replay checks the SHA-256 of each imported source and evaluates only the listed function bodies.
