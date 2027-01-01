# From retained order to a strength change

**Result.** The r19 Persistence factors cannot distinguish two representatives of the same full organizational identity class. A changing surrounding relation or a separately retained ordered record remains a candidate. We derive a signed inequality that the actual opening, closing and neighbor terms must satisfy. An arbitrarily long list of distinct effective rate pairs is required on one of the smooth recurrent D2 trajectories below. A finite window of discrete labels fails even with substantial additional instantaneous data. A finite window of real observations can carry much more information.

## 1. Which five factors can vary?

At depth $d$ let $f_{dk}([X])$ be inheritance, Bandwidth, Resolution, occupancy and closure in the order of (6.4). Write $p_d=\prod_{k=1}^5 f_{dk}$ and $P=\sum_d p_d$. These are evaluated on an identity class. Under A5 and the class arguments in (6.4) and (N.4),

$$
 X\sim Y\quad\Longrightarrow\quad
 f_{dk}([X])=f_{dk}([Y])\quad\text{for every }d,k.
$$

This is stronger than equality of total Persistence. Returning to one such class cannot by itself change these five readings. Histories returning to the class can still differ at intermediate classes. In particular, a **retained core** need not imply equality of the full interacting classes. R2 can change relational occupancy with the core protected. Concluding that the occupancy factor of that core changed would require a separate identification. Depth is distinct from a stage number or a bridge address.

A useful finite comparison has no derivatives or fitted parameters. For two source records f and F the share difference is exactly

$$
 p_d(F)-p_d(f)=\sum_{k=1}^5(F_{dk}-f_{dk})
 \prod_{j<k}F_{dj}\prod_{j>k}f_{dj}.
$$

This replaces one input at a time in the displayed source order. It works at zero factors. The summands depend on the bookkeeping order and have no independent causal status. For equal totals, absolute summability gives

$$
 \sum_{d:\,\Delta p_d>0}\Delta p_d
 =\sum_{d:\,\Delta p_d<0}(-\Delta p_d)
 =\tfrac12\sum_d|\Delta p_d|.
$$

Hence a redistribution visible in the depth profile at fixed total needs at least two changing depths. Changing individual factors can also leave every product unchanged. A reader that sees only the products misses such changes. On an ordered record apply these comparisons at every bound position. Equal terminal products do not imply equal records. Conversely, a fixed-length sequence sampled entirely within a single full class repeats the same factor data. Its labels or durations may carry separate information.

## 2. A signed native test even at saturation

For a directed pair write $a$ for its actual activation and $b$ for its successor. Set

$$
 S=\Gamma^++\Gamma^-,\qquad B=\Gamma^++\mathcal R,\qquad
 T_{S,B}(a)=\operatorname{clip}_{[0,1]}((1-S)a+B),\qquad D=b-a.
$$

Here $\mathcal R$ is the r19 reconnection or neighbor term. Compare **evaluated** pairs $(S_i,B_i)$ at different visits, allowing all their inputs to change. Assume $S_i\ge0$, as for nonnegative propensities. No upper bound is needed. For a fixed pair,

$$
 T_{S,B}(a)-a=\min(1-a,\max(-a,B-Sa))
$$

is nonincreasing in a, including both clipped tails. Consequently, if $a_i\ge a_j$ and $D_i>D_j$, for **every** $z\in[a_j,a_i]$ we require

$$
 \boxed{(1-z)(\Gamma_i^+-\Gamma_j^+)-z(\Gamma_i^--\Gamma_j^-)
        +\mathcal R_i-\mathcal R_j
        = B_i-B_j-z(S_i-S_j)\ \ge\ D_i-D_j>0 .}
$$

Indeed the difference of the two fixed-pair increments evaluated at z is at least $D_i-D_j$. The clip is increasing in the weak sense and cannot enlarge a positive raw difference. Evaluating the inequality at both endpoints suffices because the left side is affine in z. This algebra compares recorded rate values. It makes no claim that the native system can be prepared with either pair held fixed at an arbitrary input.

**Direct application.** A chain of observations ordered by nondecreasing a and strictly increasing D requires a different evaluated pair on every row. With uniform successor error at most $\varepsilon$ and exact inputs, require adjacent D gaps greater than $2\varepsilon$ and subtract $2\varepsilon$ in the bound. This is a necessary test. The standalone checker implements the longest-chain calculation and verifies the clip inequality.

For a fixed positive base $\bar w$ and the D2 product identification $w=r^2=a\bar w$, write $U=u^2/\bar w$ for the reference strong activation and $L=Ux^2$ for its weak value, with $0<x<1$ and $0<U\le1$. Each bridge's three visits are $(a,b)=(U,U),(U,L),(L,U)$. Comparing the first strong visit to the second yields

$$
 (1-U)\Delta\Gamma^+ - U\Delta\Gamma^-+\Delta\mathcal R
 \ \ge\ U(1-x^2),
$$

where the difference means first minus second. Equality holds for interior outputs. This requires at least two effective rate pairs on the repeating wave. If order is the only claimed cause, the other inputs must be matched and an inherited difference must be available before the update. This particular pair also has different incoming motions, so its contrast alone does not attribute causality.

## 3. A single recurrent History requires unboundedly many distinct responses

Assume the unforced, homogeneous, mean-free six-cycle D2 model on the positive branch. Take one compact smooth Lagrangian torus of the preceding return study with dense returns at each fixed phase modulo six. The same directed occurrence and a fixed positive base must be justified independently for the native comparison. All compared activations must lie in $[0,1]$. Use $R=r/u$, $X=H/h$, $g=X_i-X_j$ and superscripts $-,+$ for adjacent times on one chosen bridge. Then

$$
 R^+=(A-yR^2-Cg^2)R-R^-,\qquad
 a=UR^2,\qquad b=U(R^+)^2,
$$

with the original ratios $A=2+\nu r_*^2/I$, $y=\nu u^2/I$ and $C=c_A^2h^2/I$. This statement assumes the torus. It does not extend to every nearby solution or assert native admissibility of a D2 trajectory.

At one fixed return phase maximize R on the torus. Among all its maximizers choose one with maximal $R^-$. The differential of R annihilates the tangent space there. Since this space is Lagrangian, the Hamiltonian vector of R belongs to it. In the two-slice coordinates its direction increases $R^-$ alone, since the canonical momentum of the bridge is proportional to $R-R^-$. Rescale the tangent parameter so $(R^-)'(0)=1$. Along a smooth torus curve with this tangent,

$$
 a'(0)=0,\qquad b'(0)=D'(0)=-2U R^+(0)<0 .
$$

The derivative is along a family of states on the torus. The time law remains discrete. For all sufficiently small positive curve parameters, $R^-$ exceeds its maximal value at the R-maximizers. Thus R is strictly below its maximum and $a(t)<a(0)$. Since $D'<0$ locally, the mean value theorem and continuity give a subinterval on which **both** $a'<0$ and $D'<0$.

Choose a closed portion of that interval over which D falls by $d>0$. For any integer $m\ge2$ choose m points spaced by $d/(m-1)$ in D. Their activations decrease strictly in the same order. Dense forward returns of a single trajectory come arbitrarily close to these points, in the chosen order and after any finite starting time. Strict inequalities survive sufficiently close visits. Section 2 then requires m distinct native pairs. For uniform error $\varepsilon>0$, any m satisfying $2\varepsilon(m-1)<d$ is allowed. The response count must therefore grow at least proportionally to $1/\varepsilon$. The number d is an actual variation on the assumed torus. It is not a new coefficient, and there is no universal lower bound across all tori.

This excludes a fixed finite menu of evaluated pairs. Continuous inputs can make the pairs vary even when an event label repeats. That possibility needs a separate test.

## 4. How much information must History add?

Grant the reader every two-slice coordinate except the single $R^-$ of this bridge, collecting them as V. Grant q extra discrete labels, one chosen on each visit by **any** rule on History. Suppose for each possible label the predicted successor is a locally Lipschitz function of V near the maximum, with common bound K on the comparison neighborhood. This holds locally for any fixed finite collection of such functions defined there. It includes clipped proposals with locally Lipschitz rates in those variables, regardless of the sign of S.

On the same curve $V'(0)=0$ while $b'(0)\ne0$. Choose a small fixed interval of length h on which $-b'\ge c>0$ and $K\|V'\|\le c/2$. Here h denotes a curve interval only. For two points at distance s in this parameter,

$$
 |b_i-b_j|-K\|V_i-V_j\|\ \ge\ cs/2 .
$$

Visits with the same label and uniform error $\varepsilon$ require the left side at most $2\varepsilon$. Thus m equally spaced points on this interval need m labels if $4\varepsilon(m-1)<ch$. Use arbitrarily close actual returns to preserve these strict inequalities. No continuity of the label selection is required. This rules out any fixed finite label set for exact prediction. The precision bound applies to readers with a common sensitivity bound and common comparison neighborhood. K and c describe the tested functions and trajectory. Neither is a physical input.

A window of length l over a finite alphabet of size k supplies at most $k^l$ labels. Any fixed such window fails under these assumptions. This includes discrete gate histories and finitely many distinct profiles in a fixed window. Real-valued observations over finitely many times, unbounded ordered words, amplitudes retained through re-resolution and independently varying environmental profiles are outside this exclusion. At an interior output a differentiable source must still pass the local test at the maximum,

$$
 (1-a)\,\mathrm d\Gamma^+ - a\,\mathrm d\Gamma^- +\mathrm d\mathcal R
 =-2U R^+\,\mathrm dR^-.
$$

If the only extra reading is a differentiable depth profile with fixed total, its derivative must be nonzero and sum to zero for a smooth decoder to work. This requires at least two depths with opposite signed derivatives, assuming differentiability in $\ell^1$. At a zero share the derivative along the two-sided smooth curve vanishes by nonnegativity. A separate read of individual factors can bypass the product restriction, subject to the class constraint in §1.

## 5. Native decision

R2 records transferred and protected data. R6 and R7 retain conditional path and survival data. GraphHist appends ordered events on the fixed-frame branch. None of those observations in the inspected sources evaluates the opening and closing propensities from changing depth factors on an admitted varying geometry. To test a candidate, keep the full class and protected core separate, record the actual directed pair and pre-decision factor histories, then evaluate both propensities and the neighbor term independently. Compare the signed inequalities, the clipped outputs and both effective products. A variable base must be measured separately. Changing the threshold or supplying a response slope to match the target would not test this mechanism.

**Sources.** MK-ULTRA b64366b63976aba49dfb657ad3d87b3bd4ddfe14. r19 0006-Mass.md lines 25–55, 318–340 and 1553–1568. N-Nature.md lines 139–162, 540–550, 622–651 and 753–794. 0032-C17.md lines 2520–2590 and 5026–5075. GR_QMO_API_CURRENT_CANONICAL.md lines 56407–56479, 63307–63319 and 66262–66276. ER–Time Shell integration REPORT.md §7.1 lines 236–265. The torus and coordinate assumptions follow aera_ER_Return.zip, stability/stability.md and native/activation.md §3. The three-visit comparison follows aera_ER_Bridge_Energy.zip, case/direction.md. The [exact checker](check_profile.py) verifies algebra and finite tests. The compactness, tangent and recurrence arguments above are analytic.

## 6. Combining orientation with changing depth shares

There is a joint restriction under the hypotheses of [the single-trajectory projection test](../angle/orientation.md). Grant all six current strengths, d independent continuous angular inputs, a fixed finite number of discrete alternatives and exactly k potentially changing **depth shares** with one fixed total. The remaining shares are held fixed. Assume compact input domains and a locally Lipschitz rule extending to the limiting data as there. A fixed sum removes at least one of the k continuous degrees of freedom. The same dimension argument therefore requires

$$
 d+k-1\ge5 \qquad(k\ge1).
$$

| Only angular freedom supplied | Maximum d | Minimum k at fixed total |
|---|---:|---:|
| One rigid spatial rotation | 3 | 3 |
| One freely turning unit direction | 2 | 4 |
| One planar angle | 1 | 5 |
| Only a frame change | 0 | 6 |

These count independently varying shares at distinct depths. There are five factors **per share**. Recording factors separately or retaining their time series changes the input dimension. A protected class whose whole profile is fixed supplies no such variation. The bounds are necessary under these assumptions and do not identify actual varying depths. The nonresonant tori of this test are separate from the exact instability example.
