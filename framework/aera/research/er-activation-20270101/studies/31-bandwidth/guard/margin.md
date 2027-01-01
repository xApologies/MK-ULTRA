# When does the archived Bandwidth test exclude the corridor?

## What was actually executed

Study 30 uses six exposed slots with a zero reference. At each recorded mark the graph supplies the stock pairs anew. The environment persists from sample to sample. The reconstructed H2 source is a controlled observer in this use. It does not generate those marks. Its R4 map represents one candidate pair. The six slots do not represent six independently selected bridges.

The [source replay](check_h2.py) verifies the archived digests, loads only reviewed function definitions and checks all 196 distinct stock histories among the 400 schedules. With the initial empty environment, unit surface on exposed slots, unit resistance and admissibility, matched chirality, and enabled pair support, the equations on the accepted branch are

$$
G_i=C_i+C_{i+1},\quad E_i=G_i/\max G,\quad
J'=pJ+uE,\qquad V=m+vH,\quad Z=J'+V,\quad M=\max Z,
$$
$$
K_i=\frac{1+Z_i/M}{2},\qquad H'=\ell V+bK.
$$

Here $J$ is adjacency just before relaxation, $H$ is the returned corridor array and $K$ the candidate map. The archived constants are $p=(9/10)^2$, $u=1/10$, $m=11/100$, $v=1-m$, $\ell=(9/10)(67/100)$ and $b=(9/10)(33/100)$. They reproduce R2, R3, the selected write and R7. No physical ER rate is assigned.

Compare 36 groups of four histories, swapping 14 against 41 at opening and 03 against 30 at the end. The latter swap leaves the environment identical because every stock sample agrees. Opening 14 yields a higher returned corridor value at slot 5 at mark 11 in every group. The archived weighted candidate score, $\sum_i K_i^2/\sum_i K_i$, is higher in 18 and lower in 18. That score is calculated at R4. It is absent from the R2 transfer law and is not the physical bridge weight.

## A uniform guard result

Allow the pre-existing vacancy input $v_i^{\rm vac}$ to be any nonnegative profile at each observation, keeping the conditions above. Unit and zero vacancy were both run through the archived implementation as endpoint controls. Zero vacancy is the mathematical worst case for this overload term. No vacancy is inferred from the ring.

R4 strain and chirality cost vanish. Recovery equals one. The acceptance margin is

$$
D=1-\frac{\sum_i K_i (K_i-v_i^{\rm vac})_+}{\sum_i K_i}
\ge \frac{\sum_i K_i(1-K_i)}{\sum_i K_i}.
$$

R5 requires $D>0$. That inequality also suffices for the remaining R6 tests in this specialization. There is at least one positive slot and $1/2\le K_i\le 1$. The bound at zero vacancy could vanish only if all six candidates reached one simultaneously. Write $\delta$ for a common lower bound on $\max Z-\min Z$ and $M^*$ for an upper bound on $M$. The term at a minimum of $K$ gives

$$
D\ge \frac{\delta}{24 M^*}.
$$

The denominator follows from six slots, $K_{\min}\ge1/2$ and $1-K_{\min}=(\max Z-\min Z)/(2M)$. A positive bound follows for **every finite projected walk from 012012 with one sample per mark**. It includes walks extending past the recorded occurrence schedule because it only uses the projected graph. The result does not cover arbitrary omissions, other surface or resistance inputs, a coupled physical evolution, or a different R5 model.

## Reproducible interval proof of the strict bound

The [certificate](check_margin.py) uses only integer interval arithmetic and exact fractions. For the 15 unordered contact pairs propagate both a lower and an upper bound on $dJ=J_i-J_j$ and $dH=H_i-H_j$. At the destination phase of each arc use its exact exposure. The signed differences obey

$$
dJ'=p\,dJ+u\,dE,\quad dZ=dJ'+v\,dH,\quad
dH'=\ell v\,dH+\frac{b}{2M}dZ.
$$

The 108 rows have $5/8\le E_i\le 1$. Thus $J^*=u/(1-p)$, $H^*=(\ell m+b)/(1-\ell v)$, $M^*=J^*+m+vH^*$ bound the positive arrays from above. For the lower bound on $M$ begin at zero and iterate scalar lower bounds $j'=pj+u(5/8)$, $z=j'+m+vh$, $h'=\ell(m+vh)+bz/(2M^*)+b/2$. This monotone sequence gives $M\ge z>0$. Upper bounds at early cuts likewise use $E=1,K=1$. Enclose the positive gain $b/(2M)$ using those bounds. After cut 12 the lower bound at cut 12 and the global upper bound suffice. That cutoff is a proof convenience.

1. Propagate from the exact empty initial state. For each destination enclose the union over all its predecessors with coordinatewise extrema. Round every endpoint outward on an integer grid. An enclosure may forget correlations. It cannot discard a path.
2. For every phase start the tail calculation from the full difference box $[-1,1]$. Propagate with the uniform gain bounds and include the cut-12 boxes at each iteration. After refinement the checker verifies both inclusion of cut 12 and forward invariance. This bounds every later state by induction. The iteration count is irrelevant once the inclusions pass.
3. To certify a cut, propagate each predecessor box through its terminal suffix. A strictly positive lower bound or a strictly negative upper bound on any $dZ$ proves a spread. If that fails, split by one more predecessor and repeat. Check cuts 1 through 44 with their actual horizons. For every later cut the invariant boxes and uniform gains apply to every prefix of each checked suffix. The maximum suffix length used was 18, below the 32-step allowance after cut 12.
4. All 2,725 checked suffix cases, including splits, produce a certificate with a worst leaf lower bound $\delta=32833/2500000000$. This fraction is an outward proof bound, not a new constant in the update. It need not be optimal. Since every candidate step on the putative successful branch has strictly positive margin, a first failure on that branch is impossible. The physical stability of the circulating solution is a separate problem.

The two endpoints of the vacancy test illustrate something stronger than an absence of observed differences. Even arbitrarily severe depletion of **this** nonnegative vacancy field alone cannot flip this implementation's pair gate under the stated conditions. The general r19 joint occupancy test is broader.
