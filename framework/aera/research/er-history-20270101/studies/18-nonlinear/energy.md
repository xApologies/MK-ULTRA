# The nonlinear energy balance and global bounds

**Result.** The site quadratic is exactly twice the wave contribution to a particular two-slice energy after summing on the saved orbit. Off that orbit the coupled equation supplies an explicit correction and a signed energy defect. D2 permits global escape. A connected graph of persistent signed bridges, on the other hand, gives an all-time field bound with a fixed mean. Remaining in this domain is a separate dynamical question.

## 1. Which energy is under discussion?

Use r19 Gravity (2.3–7) and the MK-ULTRA ER–Time Shell checkpoint §7.1, lines 236–265. The latter's D1–D2 equations are the exploratory nonlinear branch distinguished in canonical GR QMO lines 63307–63319. No continuous-time limit is taken. Work on a fixed finite graph with positive inertias, real bridge amplitudes and nonnegative quartic coefficients. Write $D$ for the oriented edge difference, $g=DH$, $Q=(H,r)$, $M=\operatorname{diag}(I_{\rm sites},I_e)$ and
$$
 L=D^T\operatorname{diag}(c_A^2 r_e^2)D,\quad
 U(r)=\sum_e\frac{\nu_e}{4}(r_e^2-r_{*,e}^2)^2,\qquad
 V(Q)=\tfrac12 H^TL H+U(r).
$$
The superscripts $-,+$ mark the previous and next cuts. With $v=Q-Q^-$, D2 is $M(v^+-v)=-\nabla V(Q)$. Define the site differences $\pi=H-H^-$ and bridge differences $\rho=r-r^-$. The unscaled site form is $J_j=H_j^2-H_j\pi_j+\pi_j^2$. On the reference solution its normalized value $J_j/h^2$ is 3.

For a fixed homogeneous quadratic potential, r19 (2.7) on the incoming interval is exactly the following expression. Evaluate it also for D1 as a **comparison**, without asserting it must be the physical energy:
$$
 \mathcal E=\tfrac12v^TMv+V(Q)-\tfrac12 v^T\nabla V(Q).
$$
The multiplier one half is fixed by the quadratic cross term in (2.7). The definition is not unique among nonlinear continuations. It uses the **current** L at the right end of the incoming interval. Using the preceding weights in the wave term of (2.7) instead would shift that term by $\tfrac12 (H^-)^T(L^- -L)H$. On this orbit each changing edge has a vanishing gap on at least one endpoint in time, so the shift is zero. Since $\nabla_H V=L H$ and $\partial_{r_e}V=I_e(\rho_e-\rho_e^+)$, direct expansion gives
$$
 \boxed{\mathcal E=\tfrac12\sum_j J_j+
 \tfrac12(H^-)^T(LH-H)+U(r)+\tfrac12\sum_e I_e\rho_e\rho_e^+.}
$$
Thus even the wave contribution differs from the summed site expression away from the eigenvalue-one trajectory. This equation uses modal and action units. It imposes no identification with the Persistence functional.

## 2. How it changes

Subtract adjacent values, using $\tfrac12(\|v^+\|_M^2-\|v\|_M^2)=-\tfrac12(v^++v)^T\nabla V(Q)$. For $\delta Q=Q^+-Q$ the exact defect is
$$
 \mathcal E^+-\mathcal E=V(Q^+)-V(Q)
 -\tfrac12\delta Q^T[\nabla V(Q^+)+\nabla V(Q)].
$$
This is the error of the endpoint trapezoid rule applied to the potential change on the straight segment. All quadratic terms cancel. Writing $\delta$ for a forward difference and $\bar r=(r^++r)/2$, expansion of the two quartics yields
$$
 \boxed{\mathcal E^+-\mathcal E
 =-\tfrac12\sum_e\left[c_A^2\delta r_e\,\delta g_e\,\delta(r_e g_e)
                         +\nu_e\bar r_e(\delta r_e)^3\right].}
$$
Exchanging the cut endpoints reverses the defect. Both orders are legal adjacent data for the unforced reversible equations. Even pure bridge motion has a nonzero defect whenever a single positive bridge increases with $\nu_e>0$, other bridges stay fixed on that interval and $H=H^+=0$. This expression cannot give a global monotone energy law.

For the [saved orbit](input/joint_history.csv), $LH=H$ on every cut. The rising and falling bridges have opposite increments, the same midpoint, and one zero endpoint gap each. Their nonzero endpoint gaps have equal magnitude. The two defect terms therefore cancel in pairs in the homogeneous model. On the six-cycle $\sum_e\rho_e\rho_e^+=-2u^2(1-x)^2$, where the two bridge amplitudes are $u,xu$. Thus
$$
 \mathcal E_{\rm orbit}
 =9h^2+\frac{\nu}{4}\left[4(u^2-r_*^2)^2+2(x^2u^2-r_*^2)^2\right]-Iu^2(1-x)^2.
$$
This is constancy on a particular solution. The first term is $\tfrac12\sum_jJ_j$. In the symmetric site allocation of (2.7), the incoming wave energies are instead $h^2(5,8,5)/4$ repeated twice. Each site can exchange energy even though each $J_j$ is constant.

## 3. The sharp envelope fails arbitrarily close to the reference

At update zero retain the original $H,H^-,r^-$ and all current bridge amplitudes except edge 0 between sites 0 and 1. Change $r_0=u$ to $(1-\epsilon)u$, $0<\epsilon<1$. Since $c_A^2u^2=1/3$ and the other incident field gap at site 1 vanishes, the next value is
$$
 H_1^+/h=-3+(1-\epsilon)^2=-2-\epsilon(2-\epsilon).
$$
The initial site invariants are unchanged. Any sufficiently small positive perturbation preserves the order of weak and strong amplitudes, and all next amplitudes are positive by continuity. Yet the sharp normalized lower bound fails in one update. The perturbation is an alternative D2 initial condition, with no assertion that a particular native admission rule grants it. The excess tends to zero with $\epsilon$, so this is **not** evidence by itself of Lyapunov instability.

## 4. A sufficient all-time bound from the signed bridge geometry

At each cut D2 gives the exact scalar equation
$$
 I_e(r_e^++r_e^-)
 =[2I_e+\nu_e r_{*,e}^2-\nu_e r_e^2-c_A^2g_e^2]r_e .
$$
For $r_e\ne0$, the next amplitude has the same sign as the current one exactly when the old and current data satisfy
$$
 \nu_e r_e^2+c_A^2g_e^2+I_e\frac{r_e^-}{r_e}
 <2I_e+\nu_e r_{*,e}^2 .
$$
Equality means $r_e^+=0$. This is a check on the D2 state before the update. It has not been imposed as an additional rule or identified with LinkAct.

On an edge whose three consecutive amplitudes have the same nonzero sign, division by the middle value gives
$$
 \nu_e r_e^2+c_A^2g_e^2<2I_e+\nu_e r_{*,e}^2.
$$
This directly limits the bridge magnitude if $\nu_e>0$. It also limits the gap without any prescribed lower bound on $|r_e|$. With $c_A>0$ give every such edge length $G_e=\sqrt{2I_e+\nu_e r_{*,e}^2}/c_A$. If these edges connect the vertices at every cut, the distance $d_n(i,j)$ of a shortest path in those lengths bounds $|H_i-H_j|$. As there are finitely many edges with fixed lengths, this gives a uniform bound on $H_i-\overline H$. In particular, in the homogeneous ring with all six edges of persistent sign,
$$
 |H_i-\overline H|\le\frac{1}{6}\sum_{j}d_n(i,j)
 =\frac32\frac{\sqrt{2I+\nu r_*^2}}{c_A}.
$$
The numerical factor comes from the six cyclic distances $0,1,2,3,2,1$. The field mean satisfies $\Delta^2\overline H=0$, so an absolute bound requires zero mean velocity. Successive bounded cuts then bound the signed momenta as well. With positive quartic coefficients and all edges of persistent sign, both field and bridge parts of the two-slice state are bounded. If only a connected subset preserves sign, the argument bounds the field but does not bound the omitted edges.

The sign criterion can be relaxed. If $r_e\ne0$ and $(r_e^++r_e^-)/r_e$ is bounded below on a connected set, the same equation yields a gap bound with that measured lower limit. In particular bounded amplitudes and a positive lower magnitude along a connecting set suffice. Positive squared weights alone say nothing about the sign ratio. These are conditional compactness bounds. They neither guarantee persistence of the signs nor establish stability close to the wave.

## 5. A sharp escape test and an unbounded field family

For $\nu_e>0$ set $B_e^2=r_{*,e}^2+4I_e/\nu_e$. At any cut with $|r_e|>B_e$ and $|r_e|\ge |r_e^-|$, the coefficient of $r_e$ in the divided equation is at most $-2-\delta$ with $\delta=\nu_e(r_e^2-B_e^2)/I_e>0$. Consequently $|r_e^+|\ge(1+\delta)|r_e|$ and the sign flips. The estimate iterates, since the threshold excess only increases. Regardless of the field, the edge diverges. If instead $|r_e|<|r_e^-|$, the same argument applies in reverse time. Every orbit bounded **in both time directions** must satisfy $|r_e|\le B_e$. The ceiling is sharp, since $H=0$ and $r_e(n)=(-1)^n B_e$ satisfy D2. It is not an invariant box for arbitrary initial data inside it.

Escape can also involve a mean-free wave. Keep exactly both original initial field cuts. On the two repeated triples they are $H/h=(2,-1,-1)$ and $H^-/h=(1,1,-2)$, giving $\|H\|^2=\|H^-\|^2=12h^2$. Choose all current bridge magnitudes larger than their escape ceilings, at least as large as their respective previous magnitudes, and such that $c_A^2\min_e r_e^2>4$. These inequalities specify a region, with no new model coefficient. The bridge estimates keep all these inequalities true. On the mean-free six-cycle, the smallest eigenvalue of L is at least $\lambda=c_A^2\min_e r_e^2$ since the unweighted positive spectral gap is one. Thus
$$
 \|H^+\|=\|(2I-L)H-H^-\|\ge(\lambda-2)\|H\|-\|H^-\|
 \ge(\lambda-3)\|H\|.
$$
Induction gives geometric escape, starting with exactly the reference site invariants. These bridges are far from the orbit and subsequently change sign. A more restrictive physical branch would need its own admission and invariance proof. This rules out global boundedness of the unrestricted D2 model and any globally conserved functional with bounded level sets on the full reduced state space.

## 6. A polynomial obstruction even on the pure bridge slice

Assume every $\nu_e>0$. A polynomial invariant of the full two-slice map, restricted to $H=H^-=0$, is constant over **all** bridge configurations and velocities. This rules out a polynomial first integral that distinguishes pure bridge energy, without excluding a different local invariant near the nonzero circulating solution.

**One bridge.** On this invariant slice each edge has the independent map
$$
 T(s,t)=(t,at-bt^3-s),\quad a=2+\nu_e r_{*,e}^2/I_e,\quad b=\nu_e/I_e>0.
$$
With $R(s,t)=(t,s)$, one has $RTR=T^{-1}$. If a nonconstant complex polynomial $p$ obeys $p\circ T=\lambda p$, its eigenvalue is nonzero by invertibility. Then the product $P=p\cdot(p\circ R)$ is a nonconstant symmetric polynomial invariant under T and R. It is consequently invariant under the reflection $TR(s,t)=(s,as-bs^3-t)$.

Let N be the common degree of P in each variable separately. Give s weight 1 and t weight 3. The highest weighted piece $P_m$ has weighted degree $m\ge3N$. In each monomial $s^it^j$ of this piece, $i\le N$ implies $j\ge\lceil2N/3\rceil=k$. Therefore $t^k$ divides $P_m$. Reflection at highest weight gives $P_m(s,t)=P_m(s,-bs^3-t)$. Hence $(bs^3+t)^k$ divides it too. These two factors are coprime and $2k>N$, contradicting the t degree. Thus no such polynomial eigenfunction exists.

**Independent edges.** View a polynomial invariant of the product as a minimal finite sum $\sum_j p_j(s,t)q_j(\mathrm{other\ edges})$ for one edge against the remaining ones. Both families are linearly independent by minimality. Under composition with the invertible product map the span of the first family is unchanged, since it equals the coefficient space obtained by expanding in the other variables. If that span contains a nonconstant polynomial, subtract evaluation at $(0,0)$ from every member. The resulting nonzero finite-dimensional space remains invariant because T fixes the origin. Over the complex numbers it has an eigenvector, necessarily nonconstant, contradicting the one-edge result. Repeat for each edge.

The same argument excludes polynomial invariance with a varying pure bridge restriction even if a polynomial identity were first posited only on an open neighborhood of the full state. A polynomial identity on that open set extends everywhere. This last step does not apply to a relation asserted only on the lower-dimensional circulating family.

The [checker](checks/check_energy.py) verifies the algebra, orbit, bounds and reversing-map identities. The degree and boundedness conclusions also use the proofs above, rather than a finite-degree or finite-time search.
