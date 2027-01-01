# From Persistence to a permitted transfer

**Question.** Given two local snapshots, could energy have crossed the active ER contacts down the proposed gradient? There is a finite test even when no rate or speed is known. It distinguishes consistency of recorded transport from selection of a unique microscopic rule.

## 1. Three separate tests on a single ordered update

Use QMO RP-30.6–9, lines 56304–56524, r19 (6.4–5), (2.269–271), (4.16–18), (4.31), (4.108–113), (32.49–50), (32.183–196), Nature (N.7b–c). All labels must refer to the same admitted cells before and after the event. Splits, merging or moving boundaries require their own assignment of contents and boundary work. The outgoing sign is positive. All currents here are **amounts per recorded event**. Integrating a continuous current would require its own parameter interval.

1. QMO assigns a density $\rho_i=R_i T_i/V_i$ from Relationship, Transition Capacity and positive Containment Volume. For a uniform cell, test $U_i=\rho_i V_i=R_i T_i$ as its stored amount. To interpret it as transported energy, the product must be an additive balance on the tested cells. Equation (4.17) has a related *sum* of relationship-weighted capacities per volume. A supremum of feasible flows in (4.16) need never be the realized flow, nor need the separate suprema be jointly attainable. A change in capacity alone does not establish a transfer.
2. For an admitted History, $\Delta P/\epsilon_P$ measures the signed change in the scalar Persistence of (6.4). The QMO labels this recovery by dependency inference. If a corresponding local History exists for each cell in the same units, the test is $\Delta U_i=\Delta P_i/\epsilon_P$. If units are only proportional, compare cross-products of nonzero changes and independent zeros and signs across records. An additive decomposition of the whole Persistence over local cells would need proof. Closed History has zero endpoint increment even if much crossed its internal edges.
3. Let $s_i$ be the supplied external input including boundary and conversion terms. Let $B$ have column $e_i-e_j$ for a directed transfer $i\to j$. A storage comparison requires $b_i=U_i+s_i-U_i^+$ and $BJ=b$. On a closed set $\sum_i b_i=0$. For true transfer along a density gradient require the current to run from higher incoming density to lower, with zero at equality on the pure gradient branch. This is a test of that interpretation of Chat 00 0206 and (4.108). Those sources do not impose this direction on every wave.

For changing containment the exact finite identity is
$$
 V_i^+(\rho_i^+-\rho_i)=s_i-(BJ)_i-\rho_i(V_i^+-V_i).
$$
A decline in local density may be entirely due to expansion. A stationary center can carry large throughflow. Neither local density change nor a count of bridges suffices to infer the current.

## 2. Necessary and sufficient criterion without selecting conductances

Freeze one update with fixed incoming gradients and a finite set of permitted, active edges. Remove forbidden, closed and equal-density edges. Orient the rest downhill, discarding any link whose downhill direction is forbidden. Never reverse a one-way permission. Give each edge only its independently supplied nonnegative bound $u_e$, if any. Take it unbounded if no bound was given. These are bounds on amounts in this event, not rates or inferred QMO $T_i$. With no further joint restrictions, feasibility for $0\le J_e\le u_e$ is equivalent to total balance and, for **every** subset $S$,
$$
 \boxed{\sum_{i\in S} b_i\ \le\sum_{e\,\mathrm{leaving}\,S}u_e.}
$$
Necessity follows by canceling internal flows. For sufficiency add a source to every positive $b_i$ with capacity $b_i$ and connect every negative vertex to the sink with capacity $-b_i$. Set $D=\sum_{b_i>0} b_i$. Each cut of the augmented graph has capacity $D-b(S)+u(\partial^+S)$. A maximum flow exists by compactness after truncating unbounded edges at $D$ (a cut containing one is already sufficient). If it had value below $D$, the vertices reachable by residual arcs would define a cut of that smaller value, since every outgoing edge is full and every incoming one empty. This contradicts the inequality. A flow saturating the added edges gives the required $J$. On a forest each current is unique by cutting its edge. On a diamond the same two snapshots may admit a continuum of route splits. A feasible downhill current on one record need not extend to one common constitutive function across records.

Run `python3 -I -B check_balance.py` for an exact rational solver returning a feasible flow or a violated cut. The solver selects a witness for the feasibility proof only. It does not predict how the system divides its currents. Supplementary shared budgets, event ordering, probabilities and admissibility can reduce the feasible set. If relay within a step is forbidden and only incoming stock may leave, split each node into separate receiving and dispatch ports connected by the stock constraint in a time-expanded graph, or test the actual candidate current against the stock directly. Apply the test to each ordered substep if gradients change sign. Combining active sets across an entire History could admit an impossible earlier delivery.

## 3. Stricter simultaneous QMO test

Suppose the historical continuity $C$ converts to stored energy by one increasing affine law on identical cells. [The inverse argument](../reverse/shell_inverse.md) gives a condition under which affinity of this conversion is forced. Then (N.7b) gives, without a second conversion gain,
$$
 J_{ij}=\kappa a_{ij}(U_i-U_j),\qquad b=\kappa L(a)U
$$
for the transfer part, with any separate input applied after this step. Here $a$ is historical affinity and $\kappa$ the source FluxPair. Transfer on every nonzero term needs an independently permitted active bridge. The incoming definition of SiteFlux and a nonnegative outgoing convention consistent with (32.193) agree by putting the positive part on the outgoing edge and the negative part in reverse, exactly once.

For $\kappa=0$ require no historical transfer. For $\kappa>0$ with $g=L(a)U$, each nonzero pair must obey $b_i g_j=b_j g_i$ and the same ratio $b_i/g_i>0$ throughout a common-coupling run. All zero $g_i$ require zero $b_i$. If all vanish the step cannot determine a coupling. For an averaging update check $\kappa\sum_j a_{ij}\le1$. Directly measured currents must also match at the edge level. A divergence-free difference escapes a vertex-only test. A measured candidate must respect the actual capacities and the (N.7c) stress flags in continuity units.

A necessary and sufficient sign test for this edge law to be expressible by nonnegative symmetric density conductances on that snapshot is
$$
 (U_i-U_j)(\rho_i-\rho_j)\ge0,\qquad
 \rho_i=\rho_j\ \Longrightarrow\ U_i=U_j
$$
on edges with $\kappa a_{ij}>0$. Divide by the nonzero density difference to prove sufficiency. Unequal volumes can reverse the ordering. Fixed equal volumes pass. For moving equivalent surface patches with $U=A\mu$ and $A\propto\mu^{-\alpha}$ the test passes for $\alpha<1$, degenerates at 1 and fails on unequal densities above 1. A fixed-volume interpretation and a moving surface cannot be silently interchanged.

## 4. Finite gradient budget and the native minimum

At fixed positive volumes and zero sources, write $D_V=\operatorname{diag}(V)$ and $F=\tfrac12\sum_i V_i(\rho_i-\bar\rho)^2$ with fixed volume-weighted mean. Direct expansion gives
$$
 F^+-F=-\sum_e J_e(\rho_i-\rho_j)+\tfrac12\|D_V^{-1/2}BJ\|^2 .
$$
The last term is the exact overshoot cost. A signed downhill event need not reduce the spread if it sends too much. This discrete identity needs no diffusion coefficient.

There is a stronger finite-depth restriction if each *individual site change* really is a native Persistence difference subject to the same least positive difference $\epsilon_P$. In native energy units any positive change then has size at least one. No integer spectrum is presumed. On a finite closed symmetric simultaneous averaging branch with constant $\kappa>0$ and $\lambda_{\max}(L_n)\le\Lambda$, $0<\kappa\Lambda<2$, let $Z=\sum_i(U_i-\bar U)^2$. For each eigenvalue $0<x=\kappa\lambda\le\kappa\Lambda$, $2x-x^2\ge(2/(\kappa\Lambda)-1)x^2$. Hence
$$
 Z-Z^+\ge(2/(\kappa\Lambda)-1)\|U^+-U\|^2 .
$$
Every nonzero update has a positive component by conservation. There can be at most $Z_0/(2/(\kappa\Lambda)-1)$ such steps. If the graph then has a fixed connected support it must reach a uniform amount in finite active steps. In particular a strictly geometric nonzero decay continuing forever cannot simultaneously describe exact local primitive changes with this minimum. A coarse mean can have arbitrarily small differences. The QMO minimum on whole admissible histories does not automatically apply to each local cell.

For the four-site evolution in [the next note](response.md), any increase $\Delta U_i=(1-r)(-b_i)r^n$ on a low site with $0<r<1$ fails the local minimum once it drops below one native unit. This is a cutoff test for the identification, never a new rule to round the transfer.
