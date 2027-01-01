# Correspondence with native Persistence and a conditional nonlinear stability theorem

**Decision.** The circulating trajectory realizes invariant and orbital persistence in the limited senses of r19 (12.66–67). Its quadratic form agrees exactly with the modal invariant after the action's normalization. The native scalar Persistence uses additional input data. A direct smooth increasing identification near the trajectory fails if all nearby D2 steps are admitted and the inherited minimum positive Persistence increment applies. That same minimum yields a useful conditional route to nonlinear stability.

## 1. Separate the source definitions

In r19 Mass (6.4–5), (6.21) and canonical GR QMO RP-30.6–8, the full state class $[X]$ has
$$
 P(X)=\sum_d I_d B_d R_d O_d C_d,\qquad
 E_{\rm hist}(X_0\to \cdots\to X_m)=\frac{P(X_m)-P(X_0)}{\epsilon_P}.
$$
The five factors are inheritance, bandwidth, resolution, occupancy and closure. The profile is nonnegative, summable and invariant on the intended classes by the source assumptions. The source unit $\epsilon_P>0$ is the least positive admissible Persistence difference. Its existence is inherited, not derived for a continuum of D2 inputs. The energy of a closed native History is zero by telescoping. The energy of a vacuum-to-state formation may be positive. A claim about lock energy additionally requires the lock selector. The full History, including chirality and provenance, is richer than either scalar.

In r19 (12.66–69), preservation of a quantity, confinement to a set, and a Lyapunov potential are distinct tests. In (16.145–147) **witnessed Persistence** requires admissible recovery to the relevant identity class with provenance intact. On the measured scalar orbit the next five steps undo a one-step advance in the six-step projection, and on the previous linked comparison seventeen more advances give the eighteen-step return. This supplies potential recovery paths in those projections. It supplies a native witness only if the steps, identity comparison, and retained provenance are admitted. Neither the six signed cuts nor their eighteen-step linked refinement alone evaluates the five factors. The separate curvature functional (32.295) is a model family with weights, not an evaluated scalar on this ring. No weights from it are used.

## 2. Exact matching to StepInv and exact separation off the orbit

Write $H=H_n$, $H^-=H_{n-1}$, $\pi=H-H^-$, $L_n=D^T\operatorname{diag}(c_A^2r_n^2)D$ and
$$
 J_n=\sum_j(H_j^2-H_j\pi_j+\pi_j^2).
$$
The user's scalar invariant at a site is the summand divided by the saved $h^2$. The incoming r19 (2.7) expression, evaluated on the previous link weights, is $E_{n-1}=(\|\pi\|^2+H^TL_{n-1}H^-)/2$. Therefore
$$
 \frac12 J_n-E_{n-1}=\frac12H^T(I-L_{n-1})H^- .
$$
On the [saved trajectory](input/joint_history.csv), $L_{n-1}H^-=H^-$ and $J_n=18h^2$. Thus $J_n/2=E_{n-1}=9h^2$. The same holds for outgoing E. This is global. The site allocation including incident edge terms need not equal half the site summand. The positive value $9h^2$ cannot equal the net native History energy of a closed cycle. If P is constant along the orbit, both P and J have zero increments there, which tests no normalization of their levels.

For the undriven local-edge checkpoint D2 keep the two field slices unchanged at the saved state and change all four current high link coefficients from $1/3$ to $1/3+\delta$. Here $\delta$ describes an initial-data variation, not an evolution coefficient. The low entries stay $x^2/3$. For $|\delta|<(1-x^2)/3$ every amplitude can remain positive with the same high/low ordering. The previous bridge slice stays unchanged. These are valid two-slice D2 inputs. Their admission in native QMO is not assumed.

Every weak edge has zero present gap, so $L'_n H=(1+3\delta)H$. With $R=(I-L'_n)H$, the field update gives $H^+=\pi+R$ and $\pi^+=\pi-H+R$. The quadratic change and the switch-work identity are
$$
 J_{n+1}-J_n=(2\pi-H)^T R+\|R\|^2,\qquad
 E_n-E_{n-1}=\tfrac12H^T(L'_n-L_{n-1})H^-.
$$
The second follows by expanding the adjacent-step expressions and substituting the recurrence. On the chosen cuts $R=-3\delta H$, $(2\pi-H)^T H=0$, $\|H\|^2=12h^2$ and $H^TH^-=6h^2$. Hence
$$
 \boxed{\Delta J=108h^2\delta^2,\qquad \Delta E=9h^2\delta .}
$$
For arbitrarily small negative $\delta$, J grows while the field's StepInv expression decreases. At $n=0$, site 1 has next field $(-2+3\delta)h<-2h$ even though the incoming H, momentum and E were unchanged. A strict orbit cutoff and Lyapunov stability of a neighborhood are different questions. This example neither proves runaway nor assumes an independently conserved total bridge energy. See [the exact checker](checks/check_persistence.py).

## 3. A minimum-increment obstruction

Suppose the family of steps above is natively admitted near zero and the least positive difference contract applies to these steps. If $P=g(J)$ with g continuous and strictly increasing near $18h^2$, then $g(18h^2+108h^2\delta^2)-g(18h^2)$ is positive and tends to zero. This contradicts $\epsilon_P>0$. The same argument excludes a strictly increasing continuous scalar identification with E by taking $\delta>0$. No unknown positive scale can repair this contradiction. Separate bridge contributions, a restriction on the admitted inputs, a different difference domain, or a non-smooth or locally constant readout would require a different test. This is not a proof that a physical sector is continuous or that the native unit does not exist.

**Sharper memory test.** Suppose the full two-slice evolution has the form $(s,s^-)\mapsto(G(s)-s^-,s)$ with $s=(H,r)$ on the chosen domain. Assume the histories include an open neighborhood of each consecutive reference pair, $P$ depends continuously only on s, and its value is constant on that reference orbit. By the gap argument below P cannot increase on sufficiently small neighboring transitions. Any nearby $s'$ at phase n can be reached from the phase $n-1$ reference configuration by a small change of the older input. Likewise choose the old input $G(s')-s^*_{n+1}$ so that $s'$ reaches the phase $n+1$ reference configuration. Applying nonincrease at both separately admissible pairs gives $P(s^*_{n+1})\le P(s')\le P(s^*_{n-1})$. Both endpoints agree. Such a one-slice P is necessarily locally flat. A useful nonconstant certificate would require more than the raw current configuration in this setting, for example the retained signed momentum, or narrower admission. This argument uses the stated assumption that P is independent of the old input and imposes no restriction on extra historical coordinates when that assumption fails.

## 4. A conditional all-time stability route from the same gap

Let T denote the **actual admitted** m-step return in a fixed phase chart around $z_*$ on reduced states, with $Tz_*=z_*$. This must be a native identity return on the relevant quotient. If full provenance is unbounded, one needs an admissible projection that preserves P and makes the evolution well defined. The periods 6 and 18 are candidates, not proof of such a chart. Fix only those neutral variables, such as a uniform drift, which the chosen comparison genuinely excludes.

Assume P and T are continuous, the return histories exist on a connected neighborhood U, and every positive endpoint difference for these histories is at least $\epsilon_P$. The continuous image of U under $P(Tz)-P(z)$ contains zero and cannot intersect $(0,\epsilon_P)$. Therefore
$$
 P(Tz)\le P(z)\qquad (z\in U).
$$
If admissible reversal also applies to each of these histories, apply the same reasoning to the negative difference to obtain equality. If the gap is stipulated only on primitive steps, use this proof on each phase instead, requiring zero reference increment at every such step. A composite return with nonzero intermediate increments would otherwise need its own gap assumption.

**Sufficient condition.** In finite dimensions suppose P has a strict isolated local minimum at $z_*$ in U, all intermediate steps are continuous and remain admitted in the chosen tube, and the same return applies on each iteration. Choose a closed ball of radius R in U small enough to control all m intermediate observations by continuity. Choose $0<r<R$ so T sends the r-ball into the R-ball. The minimum of P on the compact annulus between r and R exceeds $P(z_*)$. Start inside the r-ball with P below that annular minimum. Nonincrease prevents the image from landing on the annulus, while continuity of T prevents jumping beyond the R-ball. The same argument repeats forever. This proves local Lyapunov stability at the chosen phase, including the intermediate steps. For boundedness alone a bounded forward-invariant sublevel would suffice. Monotonicity alone supplies neither claim. A strict local maximum works as well when the return preserves P exactly.

**An extra restriction for a volume-preserving return.** If the return actually is an iterate of unrestricted reduced D2, it is injective and preserves volume. Under the local minimum assumptions above take the nonempty open sublevel below the annular minimum, restricted to the inside of the r-ball. Call it V. It has finite volume, contains the reference and maps into itself by the trapping argument. Then T(V) and V have the same volume. Change of variables gives
$$
 \int_V [P(z)-P(Tz)]\,dz=\int_V P(z)\,dz-\int_{T(V)}P(z)\,dz=0.
$$
The continuous integrand is nonnegative, hence zero throughout V. Even without admitted reversal, this proposed certificate would have to conserve P exactly on an open neighborhood for that return. This test requires a full-dimensional volume-preserving chart. It does not automatically apply to a selection rule that drops histories or dimension.

**Which differences are admitted matters.** If the positive gap applied to all pairwise differences of Persistence values on U, continuity on U would make P constant, preventing an isolated minimum there. The theorem only needs the gap for admitted returns. Distinct nearby initial states need not be connected by an admissible transition. No integer lattice of all possible levels follows from a least positive transition increment alone.

**Computing a candidate Hessian from the five factors.** Work at an interior state in a smooth reduced chart. Suppose each nonnegative depth factor $f_{di}$ is twice continuously differentiable, $p_d=\prod_{i=1}^5 f_{di}$, and the sum and derivatives may be evaluated termwise. For active depths with $p_d>0$ put $g_d=\nabla\log p_d$. For a depth with just one zero factor denote its index by $i_0$. Then, at the reference state,
$$
 \nabla P=\sum_{p_d>0}p_d g_d,\qquad
 Q=\sum_{p_d>0}p_d\big(\nabla^2\log p_d+g_dg_d^T\big)
 +\sum_{\text{one zero}}\Big(\prod_{i\ne i_0}f_{di}\Big)\nabla^2 f_{di_0}.
$$
Every smooth nonnegative factor vanishing at an interior point has zero gradient there. This gives the displayed term for a single zero. Two or more zero factors give zero Hessian contribution. Thus a depth requiring two independent gates to open from zero cannot by itself supply quadratic control. A vanishing total gradient and strictly positive Q on all retained directions would supply the strict minimum above. The criticality and positivity checks must include bridge and signed-memory directions and have not been demonstrated on the saved ring.

**An exact screening test before attempting a nonlinear proof.** If P is twice differentiable with positive definite Hessian Q at a critical minimum and $A=DT(z_*)$, nonincrease gives $A^T Q A\preceq Q$ by Taylor expansion. For the unrestricted mean-reduced D2 map, each tangent step has determinant one because
$$
 \begin{pmatrix}DG&-I\\I&0\end{pmatrix}
 =\begin{pmatrix}I&DG\\0&I\end{pmatrix}\begin{pmatrix}0&-I\\I&0\end{pmatrix}.
$$
Thus $\det A=1$ in those coordinates. All eigenvalues of $Q^{-1/2}A^TQAQ^{-1/2}$ are at most one and positive, and their product is one. Consequently $A^T Q A=Q$. A growing multiplier or a nontrivial Jordan block on the unit circle rules out such a positive Hessian there. For a different quotient check the determinant anew. A candidate Q must come from the actual five-factor profile or another justified functional. Selecting a positive matrix from the linear data would not establish its native identity or higher-order conservation.

The current site tables do not supply that profile, a proper local minimum, or a native return chart. The theorem isolates exactly what would turn the native energy-gap assumption into a nonlinear stability certificate.

## Sources

Frozen r19 Gravity lines 88–103, Mass 33–55 and 319–331, Formal Foundations 856–885, C01 5377–5410 and C17 3888–3904. GR QMO canonical lines 56303–56483, 56764–56769, 63275–63294 and 63307–63319. The ER–Time Shell checkpoint §7.1 lines 236–265 supplies the exploratory D2 equations only. The counterexamples and implications here are calculations from those premises.
