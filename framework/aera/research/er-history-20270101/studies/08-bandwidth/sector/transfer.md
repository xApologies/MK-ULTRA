# An incoming current from the original wave recurrence

## 1. Which law supplies what?

R19 (28.39–42) supplies a domain of normalized configurations, supportable changes and a candidate configuration Laplacian. R19 (1.46–53), (2.3–7) and canonical QMO 53635–53683 supply the real unforced graph recurrence and its conserved quadratic form on an admitted wave sector. Using the recurrence on a Bandwidth graph requires the comparison in §4. This note first solves the graph problem and then tests the comparison. It uses neither the exploratory D2 bridge equation nor a scalar-gradient current law.

Take an undirected graph with symmetric fixed wave coefficients $K_{ij}=c_A^2W_{ij}\ge0$, no forcing and the same ordered labels throughout. Let $H^-,H,H^+$ be previous, current and next fields and $g_{ij}=H_i-H_j$. Put $L=L(K)$. The native update and its centered velocity give
$$
 H^+=2H-H^--LH,\qquad
 v=(H^+-H^-)/2=H-H^- - LH/2.
$$
The last expression needs **incoming data only**. For the symmetric split of (2.7) take
$$
 E_i^-=\tfrac12(H_i-H_i^-)^2+\tfrac14\sum_j K_{ij}g^-_{ij}g_{ij},
 \qquad J_{ij}=\tfrac12 K_{ij}g_{ij}(v_i+v_j).
$$
Positive J means outflow. Shifting the interval forward defines $E_i$. The kinetic difference is $-v_i(LH)_i$. The incident potential difference is $\tfrac12\sum_j K_{ij}g_{ij}(v_i-v_j)$. Thus $E_i-E_i^-=-\sum_jJ_{ij}$ and $J_{ij}=-J_{ji}$. This gives an explicit local realization of the balance in (2.269–271) in discrete wave units. A general state need not have nonnegative local E or enough content to pay every outgoing amount. Those tests matter for (32.193–194).

**Local uniqueness at this allocation.** Fix a simple graph. Require a current on an edge to depend only on the two endpoint values of H and v and the fixed background, to give this balance for every real state and to vanish at rest. Two such rules differ by a flow of zero divergence. The incoming pair can realize arbitrary H and v by setting $H^-=H-LH/2-v$. At i, vary only the variables at one neighbor j. Only the difference on edge ij can change, so it cannot change. Repeating at j excludes dependence on i as well. Evaluation at rest gives zero. This uniqueness uses the full two-slice state space, not just a restricted orbit. A different allocation, nonlocal rules or a smaller input domain need separate treatment.

The velocity sum can be nonzero at equal stored energies. A previous sample fixes the sign that the present field can hide. Locality is in $(H,v)$. Computing v from raw H requires the neighboring field differences too.

## 2. The fixed graph can reproduce the previous signed record exactly

Use the six-cycle with positive direction $j\to j+1$. The recorded field is $H_j[n]=h(-1)^n(2,-1,-1)_{j-n\bmod3}$, $h>0$. Both neighboring time slices sum to H. Therefore $LH=H$. At a site with value $-h$ next to a site with $2h$, or at its simultaneous sign reversal, the other neighbor has the same field as the first site. The nonzero drop has magnitude $3h$ and the required force has magnitude h. Its coefficient is **forced** to be $1/3$. Every bond has a nonzero drop during two of three updates. Hence the only fixed nearest-neighbor assignment on the given labels is
$$
 K_{j,j+1}=1/3 \quad\text{for all j}.
$$
This is a constraint on the product of squared speed and strength. It determines neither factor separately. Equivalently the measured six-step phase $\pi/3$ forces the eigenvalue one by (1.51).

The earlier moving weights differed from $1/3$ only on zero instantaneous drops. They yield the same forces, currents and outgoing interval energies because every appearance of the instantaneous K in these expressions multiplies g. Consequently the earlier 108 readings do not by themselves establish a moving geometry. A second independent incident field with nonzero drop on a previously invisible bond distinguishes the operators. The current result leaves D2 as a separate bridge dynamics. A fixed graph can carry the wave without activating that replacement.

## 3. A sharp transmission bound, with its equality case

Allow every real wave even under the geometric half-turn and of zero spatial mean on this fixed graph. Use one repeated triple $X$, $V=v$ on its mean-free plane with ordinary Euclidean norm. Here $L X=X$, $X^+=X/2+V$ and $V^+=V/2-3X/4$. Let
$$
 O=X_0 V_1-X_1 V_0=X^-_0 X_1-X^-_1 X_0 .
$$
It has the same value at each cyclic pair. The linear two-slice matrix has determinant one, so O is constant. Write $\mathcal E$ for total incident energy on one triple and $\mathcal J$ for its sum of directed currents. Direct substitution gives
$$
 \mathcal E=\tfrac12\|V\|^2+\tfrac38\|X\|^2,\qquad
 \mathcal J=O/2,\qquad
 3O^2=\|X\|^2\|V\|^2-(X\cdot V)^2.
$$
Completing the square gives the exact deficit
$$
 4(\mathcal E^2-9\mathcal J^2)
 = (\|V\|^2-3\|X\|^2/4)^2+3(X\cdot V)^2 .
$$
It follows that $|\mathcal J|/\mathcal E\le1/3$ for nonzero data, in sites per update. Equality requires and suffices that V is perpendicular to X and has length $\sqrt3\|X\|/2$. These are the two pure traveling directions. On either one, with $s=\operatorname{sgn}O$,
$$
 V_i+V_{i+1}=s g_i/2,\qquad J_{i,i+1}=s g_i^2/12.
$$
Indeed $V=s(X_2-X_1,X_0-X_2,X_1-X_0)/2$ gives the required oriented perpendicular. Reversed ordering reverses the signs. The exact pointwise amounts and positivity for every phase are derived in the phase note.

**Consequence for closed transfers.** Suppose a positive content of fixed total is identified with these wave energies and follows single-bond transfers or waits. If all of it completes a net backward circuit by step 18, the total signed displacement divided by that total must be at most $-6$. The bound gives at least $-18/3=-6$. Thus equality is forced, the incident wave must be purely traveling and every share must complete exactly one net circuit, except on a set of zero content. This argument uses the signed net displacement even if hidden opposite flows are allowed. The matching construction uses no such extra flows. The 18-step requirement is the previous shortest all-moving return, not an independent physical axiom.

**Indefinite statement within this sector.** In the fixed graph every mean-free, half-turn-even wave repeats after six updates, since $X^{++}=X^+-X$. The signed spatial mean is constant, and the incoming two-sample winding survives forever when $O\ne0$. Perturbations confined to this linear sector with nonzero O retain their direction if they remain on the same side of zero. They need not saturate the bound or have the exact traveling path decomposition. Nothing here proves indefinite nonlinear stability of moving D2 edges.

## 4. The exact Unit-String and Bandwidth test

Apply (28.39–42), (32.380a–f), (32.432–444), (32.475a), QMO 65406–65436 and 65576–65681. The following **conditional comparison** tests the row-normalized transition convention. The original symmetric ER graph of §§1–3 needs no such normalization.

Suppose actual admitted Unit-String configurations carry a port label j on the six-cycle, with an identified orientation, time order and the required native valuation. Denote by $QX$ the amplitude assigning $X_{j\bmod3}$ to each such configuration. This Q is a lift of functions. It does not identify individual events. Use disjoint admitted primitive histories, each counted once, with their source-defined initialization and original products. For a retained start c let $M_k(c)$ be the sum of those raw accepted masses whose assembled targets have residue k, and $Z(c)=\sum_k M_k(c)>0$. Let T average over those targets, so that $(T QX)(c)=\sum_k M_k(c)X_k/Z(c)$. Let $\mu>0$ denote the supplied conversion multiplying $I-T$ in the wave equation. No value is chosen for it.

For a start of residue s, the identity
$$
 \mu(I-T)QX=QX \qquad\text{on the entire centered triple plane}
$$
holds **if and only if**, at every such start,
$$
 \boxed{\frac{M_{s-1}}{Z}=\frac{M_{s+1}}{Z}=\frac1{3\mu},
 \qquad \frac{M_s}{Z}=1-\frac2{3\mu}.}
$$
To prove this, the difference between the transition row and $(1-1/\mu)e_s^T$ must annihilate all centered triples. It must be constant across the three columns. Its sum is $1/\mu$, giving the result. Equivalently test two independent incident patterns at the same retained operator. One field on one step can be blind to an edge. The test is per actual history when the kernel depends on context. It requires $\mu\ge2/3$ and if there is no within-residue target it forces $\mu=2/3$. A forbidden stay cannot be introduced to repair the row.

This is a necessary and sufficient **modal** comparison on this specified quotient. A signed transfer on the six distinct labeled sites further requires the cross-residue channels to be the actual two neighbors, with no hidden boundary exchange and the symmetric effective weights of §2, or a separately proved equivalent lifting of currents. For the unnormalized $D-W$ construction, the two cross-residue sums of effective coefficients must each equal $1/3$ by the same argument. Within-residue interactions are invisible on the centered triple lift.

**Two different uses of an edge.** On this modal comparison both neighbor residues carry positive spectral coupling. In the measured no-counterflow account, a share moves only backward or waits. The same row cannot be both the spectral transition row just derived and the one-way material routing fractions. A bidirectional coupling can still give a directed current on a traveling solution. A source-defined identification of its wave energy with transferable native continuity, actual labeled event witnesses and their permissions is needed. A frame-only action on a fixed mark does not supply this identification.
