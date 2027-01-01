# The return metric from the two independent ER measurements

*New derivation for the review. The graph and contact marks are archived. The identification with physical space, choice of memory response and equality to the full Time Shell are hypotheses. Here “return” means a net marked crossing on a closed path.*

## 1. What the native records require

The [current QMO](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L63174-L63271) requires the same fixed point, metric and matter history. With the declared differentiable maps, $B_0=D R_C$ and $A_0=B_0D F_g$, the source response is

$$
 h=\Pi_T(q_*),\quad q_*=R_C[\delta C_m+F_g(q_*)],\qquad
 \delta g=D\Pi_T(I-A_0)^{-1}B_0\,\delta(\delta C_m).
$$

The derivative assumes invertibility and fixed other inputs. Any additional explicit dependence contributes its own term. The question below is whether an ER block is compatible with a metric that reads the *same* propagation cone. In the four-channel square invertible branch of (2.19), at fixed other data, $\delta W=\Xi^{-1}\delta g_{ER}\Xi^{-T}/g_{ER}^{\rm gain}$. If those weights also drive the graph, its response must be $\delta L=\operatorname{diag}(\delta W\,\mathbf1)-\delta W$. Starting from zero off-diagonal strengths on a two-sided differentiable nonnegative path forces all off-diagonal first derivatives to vanish, by the minimum condition. A purely diagonal background has no graph cone. The interior Science01 test in back_history.md avoids that boundary but still loses one variation in the Laplacian. The following many-site calculation never assumes this square inverse for 24 sites.

## 2. Two independent ways to calculate the same geometry

Take a connected cell with one orientation of each bond, vertex incidence $B$ positive at the tail, diagonal positive bond strengths $K$, vertex adjacency $W$, row sums $D=\operatorname{diag}(W\mathbf1)$ and $L=BKB^T=D-W$. Write $d$ for edge translation columns. Require their cycle periods to have full column rank. In ER99's closed test the last two bridges carry the two unit marks. See [ER99](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/gravity-and-er-foam/AERA_r19_ER120_20261229/studies/ER99/winding_check.py#L14-L74) and the [periodic cone](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/research/reverse-audit-r19/derivations.md).

**Wave calculation.** For return covector $k$, minimize $\|dk-B^T\chi\|_K^2$ over site potentials. The minimizing residual and the normalized cone are

$$
 r=d-B^TL^+BKd,\qquad C_0=r^TKr,\qquad BKr=0 .
$$

Here the graph inverse acts on the zero-mean subspace. The rank assumption gives $C_0>0$. When the fixed scalar wave comparison applies, the dimensional cone is $C=\sigma C_0$, with $\sigma=c_A^2/(mT^2)$ for $m$ sites and one representative per undirected bond under the specified time and coordinate conversions. Physical displacements must be expressed in the chosen chart.

**Current calculation.** Independently minimize $\operatorname{tr}(F^TK^{-1}F)$ under $BF=0,\ d^TF=I$. The columns of $F$ are unit marked currents. The stationary equations give $F=K(B^TV+A)$, with $A=dZ$ the applied drops and $V$ a zero-mean potential. These variables can be solved simultaneously, without inserting the wave answer. From conservation $V=-L^+BKdZ$ and $F=KrZ$. The marks then give $C_0 Z=I$. Multiplication by $F^T$ gives

$$
 Z=F^TK^{-1}F=C_0^{-1}.
$$

Existence and uniqueness follow from the full row rank of the independent conservation and return constraints and strict positivity of $K^{-1}$. Thus effective resistance is exactly the shape of the reciprocal cone. No fitted scale entered this identity.

## 3. Complete the energy balance in the original site variables

For any representation of the same drops with $B F=0$, we have $BKA=-LV$. Expand $F^TK^{-1}F$ and eliminate the cross terms. This proves

$$
 \boxed{Z=\underbrace{V^TWV}_{P}+\underbrace{A^TKA-V^TDV}_{Q}.}
$$

The first term has the precise site-potential form of the [ER97 comparison](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/gravity-and-er-foam/AERA_r19_ER120_20261229/studies/ER97/README.md). The other two terms come from the imposed drops and the weighted site squares. Each is computable without the target metric. Under $V\mapsto V+H,\ A\mapsto A-B^TH$, the total stays unchanged because $F$ does. Separate terms can change. Reassigning the drops is an algebraic change of representatives, not a claim that every new assignment is an allowed physical drive.

On the archived closed test, the simultaneous solve reproduces ER97's $V$ exactly, including the passive first contact. Its two marked drives sit on the other bridges. The result per unit common normalization is

$$
 Z=\frac1{33}\begin{pmatrix}130&73\\73&146\end{pmatrix},\quad
 P=\frac1{2178}\begin{pmatrix}115043&129887\\129887&149763\end{pmatrix},\quad
 Q=\frac1{2178}\begin{pmatrix}-106463&-125069\\-125069&-140127\end{pmatrix}.
$$

Here $\det Q=-1495690/9801$. At this common normalization in this representative, the missing block is indefinite and rank two. A single phase term proportional to a covector square cannot equal it. This conclusion concerns the whole reference block with that split. It does not rule out an independent background, different normalization, other chromatic terms or a difference of two phase terms. The fixed-gain first-variation tests are in back_ports.md. In particular, a change of potential by a common constant at first order contributes zero to $P$ on this symmetric zero-mean example since $\mathbf1^TWV=0$ by bead exchange.

**Physical scope.** The identity supplies a candidate *total return geometry* and an explicit condition on the unaccounted terms. It does not authorize inserting $Q$ into r19 (1.334). In the same normalized chart, an independently obtained spatial block $\gamma_{\rm read}$ must satisfy $\gamma_{\rm read}=(n/\sigma)Z$ for the full-rank spatial test, or on a decoupled transverse block. If $\gamma_{\rm read}=S+gP$, then $S=(n/\sigma-g)P+(n/\sigma)Q$ is necessary and sufficient. $S$ must be evaluated from the underlying state, without defining it by this target. For a varying graph, the solve generally depends nonlinearly on the weights. This explains why the [ER200 rank bound](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/framework/aera/research/er200-metric-recovery/README.md) for a jointly affine metric and weights does not apply to this construction.

## 4. Reverse both shape readings

Write the returned metric variation, divided by the **reference** scale, as $Y=a Z_a+b Z_b+sZ$, where $s$ is fractional scale change. The two weight tangents are defined in back_ports.md. Linear independence follows from $\det[\operatorname{vec}Z_a,\operatorname{vec}Z_b,\operatorname{vec}Z]=-30020/3267$, with $\operatorname{vec}Y=(Y_{11},Y_{12},Y_{22})^T$. Thus

$$
 \begin{pmatrix}a\\b\\s\end{pmatrix}=
 \begin{pmatrix}
 -219/395&219/395&171/790\\
 219/790&4437/7505&-4071/7505\\
 15/79&-15/79&12/79
 \end{pmatrix}
 \begin{pmatrix}Y_{11}\\Y_{12}\\Y_{22}\end{pmatrix}.
$$

Both first rows annihilate $Z$. Even without knowing the first-order scale change one can reconstruct both memory amplitudes in this test. This is a local derivative result in the specified family. The inverse function theorem also gives local nonlinear uniqueness around the positive unit point for the arithmetic family with one freely varying positive overall scale. If the shell density law fixes that scale, the third row becomes an additional consistency check.

## 5. Where the third direction matters

With three independent marks the same solve gives $Z_3$. For $r_\mu=\mu_f/\mu_v$ and the ER200 *spatial* determinant hypothesis, the actual reconstruction is

$$
 \gamma_f=\left(\frac{\det\gamma_v\,r_\mu^{-2\alpha}}{\det Z_{3,f}}\right)^{1/3} Z_{3,f},
 \qquad n_f=\sigma_f\left(\frac{\det\gamma_v\,r_\mu^{-2\alpha}}{\det Z_{3,f}}\right)^{1/3}.
$$

The common wave scale cancels from the spatial metric, though the lapse still depends on it. Shift and identification of events are additional data. A two-dimensional induced shell requires the separate calculation in back_pole.md.

Adding a third mark generally changes the apparent transverse block. For the independent control with one extra unit period on oriented bond $0\to1$, the unit graph gives

$$
 Z_3=\frac1{561}\begin{pmatrix}2722&1561&1056\\1561&2682&660\\1056&660&2178\end{pmatrix}.
$$

If $Z_3$ has blocks $(A,b;b^T,c)$, the two-mark result is $A-bb^T/c$, not necessarily $A$. This is the distinction between freeing the third current and forcing it to zero. The extra mark is a rank control only. ER99 and ER200 have not selected this edge as the third physical coordinate.

**Checks.** Run `python -B return_identity.py` in replay. The two independent solves agree in exact arithmetic on the unit test, unequal weights, either internal switch treated as unmarked, and two three-mark controls. Both switches use the declared new comparison conventions, not a reconstruction of an unreported experiment.
