# Vera · From scattering back to the graph

## What the calculation settles

On the **matched, flat Einstein plus phase–chromatic branch**, all connected, nonexceptional tree amplitudes with one soft graviton and finitely many hard gravitons or scalar normal modes have the same leading soft coefficient. The hard graviton carries that coefficient too. The remainder is bounded at fixed regular hard data. An explicit nonzero example is elastic graviton–scalar scattering followed by soft emission. All four elastic diagrams enter the check. The effect is shared with Einstein gravity, so success here supplies no distinguishing observation for aera.

This extends the single-leg calculations in r19 and the handoff. It is a derivation *within the chosen readable action*, not evidence that a native graph, its History, the Time Shell and its finite-dimensional update realize this scattering. A conventional perturbative prescription is explicit below. No coefficient was fitted. The forward and reverse constructions need to agree on physical states and their interactions before the result can be attributed to the native substrate.

## 1. Inputs and exact scope

The source pin is [b64366b](https://github.com/xApologies/MK-ULTRA/tree/b64366b63976aba49dfb657ad3d87b3bd4ddfe14). Line numbers use the unmodified Markdown files. Q is the [canonical QMO](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md). C1, C2 and C3 denote 0001-Graviton, 0002-Gravity and 0003-Quantum in framework/aera/r19/edition/chapters.

| Input | Source | Use |
| --- | --- | --- |
| Proposed soft amplitude and prior scalar attachment | Q 54127–54176, C1 1586–1630, (1.160–163) | Target and its historical limits |
| Einstein action, linearized Einstein operator, interactions | C2 1183–1216, 1311–1336, 2054–2064, (2.91–93), (2.99–101), (2.166) | Flat branch with independently variable metric |
| Scalar action, stress, Noether identity, normal modes | C2 404–478, (2.27–34), Q 65185–65221, (2.342a–c) | One phase and seven chromatic coordinates with full derivative mixing |
| Radiative normalization and sign | C1 1546–1565, C2 1378–1388 and 1470–1481, C3 2038–2078, (3.155–158) | Orthonormal TT basis and signed metric conversion |
| Native quantum status | Q 66282–66461, C3 5614–5654, (3.435–437) | Finite-bandwidth assumptions, isometry on its image |
| Earlier deductions | Handoff 03_Graviton/proofs/back_pole.md §2, back_history.md result 2, 01_New_results/C_Quantum/quantum_branch.md §§1–2 | Canonical magnitude and sign, eight-field external leg, finite-state free vacuum check |

Use four dimensions, signature $(-+++)$ and $c=\hbar=1$. Take the matched action (2.91) with **only** (2.27) as dynamical matter, flat metric, constant scalar value $\phi_*$, $dP(\phi_*)=0$ and $\Lambda+8\pi G_N P(\phi_*)=0$. These conditions remove all linear terms and the total constant potential density. Assume $G_N>0$, sufficient differentiability at the chosen valence, $K_*\succ0$, and $M_*=\operatorname{Hess}P(\phi_*)\succeq0$. The matrix $K_*$ is (2.32) evaluated at that background. At quadratic order $K_*$ and $M_*$ have a common generalized orthonormal basis $u_a$ by diagonalizing $K_*^{-1/2}M_*K_*^{-1/2}$. Thus $M_*u_a=m_a^2K_*u_a$ and $u_a^TK_*u_b=\delta_{ab}$. No small mixing is assumed. The scalar background is constant, so the metric has no bilinear mixing with a scalar. Vertices containing a single scalar and any number of gravitons vanish.

Use connected tree diagrams, amputate external propagators, strip the total momentum delta function, and define the amplitude by $i\mathcal M$ in the $e^{iS}$ convention. Use the free, unit-residue physical external states, linear de Donder gauge, the tree Feynman prescription and the stated classical vertices. Gauge fixing is quadratic in the fluctuating field with respect to the reference flat metric. Ghost vertices do not contribute with only physical external trees because contracting their paired ghost legs requires a cycle. This is an explicit comparison prescription. It does not follow from the QMO path-composition rule. The conclusions are exact for this tree prescription. They do not require convergence of the full perturbation series.

## 2. Kinetic normalization and the graviton current

Write $H=g-\eta=\sigma h^q$ with $\sigma=-\kappa_q$. The earlier handoff gives $S^{(2)}_{\rm TT}=(64\pi G_N)^{-1}\int H^{ij}\Box H_{ij}$ from the Taylor half of (2.93) and $G^{(1)}_{\rm TT}=-\Box H/2$. Unit Frobenius norm of the real polarization tensors makes each physical field canonical at $\sigma^2=32\pi G_N$. The metric insertion is then $\sigma h^q_{\mu\nu}T^{\mu\nu}/2$. This determines the ratio to the adopted $G_N$, without determining either the value of $G_N$ or an absolute native scale.

For a symmetric tensor $a$, write $\bar a=a-\eta\,{\rm tr}(a)/2$, with trace reversal denoted by $\mathcal P$. In four dimensions $\mathcal P^2=I$. For two canonical polarizations $f,w$ of opposite Fourier momenta, the **ungauged** Hessian from (2.99) is

$$
-2 f:G^{(1)}[w]
 =-p^2 f:\bar w+2(p\cdot\bar f)\cdot(p\cdot\bar w).
$$

Indeed the coefficient is $-\sigma^2/(16\pi G_N)=-2$. Inserting the two divergence terms in (2.99) gives the second product including its traces. Removing that product in the inverse by linear de Donder gauge gives propagator $-i\mathcal P/(p^2-i0)$. On a nonzero null momentum the four harmonic conditions and four residual pure gauges leave two TT polarizations. In a frame $p\propto(1,0,0,1)$ the gauge map $\xi\mapsto p_\mu\xi_\nu+p_\nu\xi_\mu$ fixes the four time components uniquely, and the harmonic conditions then set $h_{3i}=0$ and $h_{11}+h_{22}=0$. The restricted kinetic norm is positive. This counts the states of the matched free theory.

**Why the hard graviton current is conserved.** Let $J$ be the amputated sum of trees with one graviton index pair left open and all other external waves physical. Work with distinct formal wave labels. Expand the classical equations in the labels with one free solution per label. At every subset of two or more labels, the nonlinear source uses proper subsets. Inverting the linear operator gives the rooted trees recursively, because the Taylor factorial cancels the permutations of the labeled subtrees at each vertex. Equivalently, each vertex times its outgoing propagator gives the negative inverse Hessian times the corresponding interaction derivative. The last open leg has no such inverse.

Suppose all proper subsets required by the recursion solve the ungauged equations through their orders. The divergence of the full metric residual is proportional to the scalar residuals times $\partial\phi$ by the Bianchi identity and (2.33). At the current order the connection terms multiply lower metric residuals, and the new scalar residual multiplies $\partial\phi_*=0$. All vanish. The divergence of the linear Einstein operator vanishes identically. The remaining nonlinear source is therefore conserved, $p_\mu J^{\mu\nu}=0$. At every nonresonant internal step the de Donder inverse applied to it obeys the harmonic condition, solving the ungauged equation and completing the induction. The same argument at the last step gives conservation without dividing by its possibly zero mass shell. This step needs the complete currents, including contact diagrams.

## 3. One soft insertion, including an external graviton

Choose $n\ge4$ hard particles and one extra outgoing graviton of momentum $tk$ where $k^2=0$, $t\downarrow0$, with fixed symmetric TT polarization $e$. The signed momenta $p_i(t)$ are all outgoing, including negatives of the physical incoming momenta. Require a $C^1$ on-shell, momentum-conserving family including the hard polarizations, and $p_i(0)\cdot k\ne0$. For hard subsets with at least two hard legs on either side, require all relevant internal propagator denominators to be nonzero at $t=0$. It suffices to check the denominators of every allowed internal species in the recursion. Factorization channels, forward singularities and collinear soft limits require separate analysis. The $i0$ prescription means the boundary value away from the pole before the soft limit.

**Scalar leg.** Set $p=p_i(t)$ and $P=p+tk$. Transversality and tracelessness reduce the two-scalar vertex to $i\sigma e(p,p)u_a^T K_*$. Multiplying by $-i(P^2 K_*+M_*)^{-1}$ gives

$$
\frac{\sigma e(p,p)}{2t\,p\cdot k}u_a^T.
$$

The left eigenvector identity proves this even for equal masses. Derivatives of the field-space metric enter higher vertices, which stay in the hard amplitude and regular diagrams.

**Hard graviton leg.** At $t=0$ let $f$ denote the hard TT polarization and put $w=\mathcal P J$ for the other end of the nearly on-shell propagator, with the scalar denominator removed. Then $p\cdot\bar w=0$ by §2. The zero soft momentum cubic vertex is the derivative of the ungauged Hessian at the constant background $g_B=\eta+a\sigma e$, keeping covariant hard momenta and fields fixed during this derivative. Indeed any term differentiating the soft wave vanishes at zero momentum. The flat Hessian above holds with all contractions made by $g_B$ and density $\sqrt{-g_B}$. Upon differentiating at $a=0$, both factors of the divergence product vanish before differentiation. Derivatives of the density, the contraction and trace reversal in the first term are multiplied by $p^2=0$. Only

$$
-\frac{d}{da}p_{g_B}^2\bigg|_0 f:\bar w
 =\sigma e(p,p)\,f:J
$$

survives. The Taylor derivative includes all three field placements. The vertex factor $i$ cancels the $-i$ of the propagator. Its denominator is $2t\,p\cdot k$. Thus the hard graviton has exactly the scalar coefficient and the remaining contraction is the same on-shell hard amplitude. There is no adjustable graviton self-coupling here.

**Remainder.** Every tree has vertices of valence at least three after absorbing all quadratic terms. At fixed external count the tree identity $\sum_v(d_v-2)=n-1$ bounds both the number of vertices and their degrees. The species set is finite. Cutting an internal line splits the leaves into sets of size at least two. The only unbounded propagator allowed by the hypotheses isolates the pair $\{tk,p_i(t)\}$ at a trivalent vertex. Two different such cuts would overlap without nesting and cannot occur in one tree. For each such pair the remaining amputated sum is $C^1$ down to zero and reduces at zero to the full hard sum, by deletion and reattachment of the labeled vertex. All other diagrams are bounded. More explicitly, group the pole sums as $A_i(t)/t$ and write regular diagrams as $B_j(t)$. A common small interval $[0,t_0]$ exists on which

$$
\left|\mathcal M_{n+1}(t)-\frac{1}{t}\sum_i A_i(0)\right|
\le\sum_i\sup_{[0,t_0]}|A_i'|+\sum_j\sup_{[0,t_0]}|B_j| <\infty .
$$

Consequently for the specified tree theory, putting $p_i=p_i(0)$,

$$
\boxed{\displaystyle
\mathcal M_{n+1}(t)=
\frac{\sigma}{2t}\left(\sum_{i=1}^n\frac{e(p_i,p_i)}{p_i\cdot k}\right)
\mathcal M_n(0)+O(1) .}
$$

This is the convention of (1.163) with $\kappa_{\rm soft}=\sigma$ for identical external polarization convention. Replacing $e$ by $k\xi+\xi k$ in the pole gives a multiple of $\sum p_i\cdot\xi=0$. The bounded error is local in the hard data and can grow near another pole. No loops, simultaneous singular limits or sums over unbounded valence enter this result.

## 4. A graviton–matter observable with nonzero hard and soft amplitudes

Take any healthy external scalar normal mode of mass $m$ and scatter it elastically from one graviton in the center-of-momentum frame. Use incident and outgoing graviton momenta $K,L$ and scalar momenta $p,q$,

$$
 K=(b,b,0,0),\quad L=(b,b\cos\theta,b\sin\theta,0),\qquad
 p=(E,-b,0,0),\quad q=(E,-b\cos\theta,-b\sin\theta,0),
$$

with $E^2=m^2+b^2$, $b>0$, $0<\theta<\pi$. Define $s=(E+b)^2$, $z=\tan(\theta/2)$ and $r=m^2 z^2/s$. Unit screen vectors in the scattering plane are $u=(0,1,0)$ and $v=(-\sin\theta,\cos\theta,0)$ respectively. Use $w=(0,0,1)$ out of plane. For either in-plane vector $a$, take real polarizations $(aa^T-ww^T)/\sqrt2$ and $(aw^T+wa^T)/\sqrt2$ with zero time components.

The four possible diagrams are the two scalar exchanges, the two-graviton scalar contact and one graviton exchange. A third scalar vertex cannot contribute because an $hh\phi$ vertex is absent. The two-scalar coupling is diagonal in the normal modes, which rules out an intermediate change of species. For incoming and outgoing polarization tensors $f,g$ respectively, let $D=\operatorname{diag}(-1,1,1,1)$, $Q=K-L$ and

$$
 B^{\mu\nu}=p^\mu q^\nu+q^\mu p^\nu-\eta^{\mu\nu}(p\cdot q+m^2).
$$

Here $R_{fg}$ is the mixed Ricci coefficient of two *unit metric* perturbations $f,g$ with Fourier momenta $K,-L$ respectively. The scalar action gives the two exchange terms and the mixed derivative of $\sqrt{-g}g^{-1}$ and $\sqrt{-g}$ gives the contact. The cubic Einstein term is the second variation of (2.93) on $f,g$. Their linear Ricci tensors vanish, leaving $-2\sigma\,\overline{R_{fg}}$ as the open vertex before multiplication by $i$. The trace reversal of the exchanged propagator removes this bar in four dimensions. This gives the complete, real tree amplitude away from the poles,

$$
\begin{aligned}
\frac{\mathcal M(f,g)}{\sigma^2}={}&
 \frac{f(p,p)g(q,q)}{2p\cdot K}+
 \frac{g(p,p)f(q,q)}{-2p\cdot L}\\
&-p^T(fDg+gDf)q+\tfrac12{\rm tr}(fDgD)(p\cdot q+m^2)
-\frac{B^{\mu\nu}(R_{fg})_{\mu\nu}}{Q^2}.
\end{aligned}
$$

For reproducibility take $U=DK$, $V=-DL$, $W=U+V$. Let $A^\rho_{\mu\nu}=\eta^{\rho a}(U_\mu f_{a\nu}+U_\nu f_{a\mu}-U_a f_{\mu\nu})/2$, and let $A'$ use $V,g$. Then $C^\rho_{\mu\nu}=-f^\rho{}_a A'^a_{\mu\nu}-g^\rho{}_a A^a_{\mu\nu}$ and

$$
(R_{fg})_{\mu\nu}=-W_a C^a_{\mu\nu}+W_\nu C^a_{\mu a}
 +A^a_{\nu d}A'^d_{\mu a}+A'^a_{\nu d}A^d_{\mu a}.
$$

The two omitted linear Christoffel traces vanish on TT inputs. Summing the four terms gives, in the ordered $(+,\times)$ bases,

$$
\mathcal M=\frac{\sigma^2 s}{4z^2}
 \begin{pmatrix}
 (1+r^2)/(1+r)&0\\
 0&1-r
 \end{pmatrix}.
$$

Use one-particle normalization $2E_{\bf p}(2\pi)^3\delta^3({\bf p}-{\bf p}')$ and the conventional scattering flux. Integrating the outgoing energy delta function yields $d\Phi_2/d\Omega=b/(16\pi^2\sqrt{s})$. Indeed its radial Jacobian is $1/(1+b/E)$ and the pre-Jacobian coefficient is $b^2/(16\pi^2 b E)$. Dividing by incident flux $4 b\sqrt{s}$ and averaging over the two incoming, summing over the two outgoing polarizations gives

$$
\boxed{\displaystyle \frac{d\sigma_{\rm el}}{d\Omega}
=\frac{\operatorname{tr}(\mathcal M^\dagger\mathcal M)}{128\pi^2s}
=G_N^2 s\frac{1+r^4}{z^4(1+r)^2}.}
$$

This is an area in the stated units. The massless limit gives $G_N^2 s/z^4$ and equal linear polarization amplitudes. At $b/m\to0$ with $m>0$ it tends to $G_N^2m^2(\cos^8(\theta/2)+\sin^8(\theta/2))/\sin^4(\theta/2)$. The forward angular integral diverges. No finite total cross section follows without an angular prescription. This is a formal leading tree result in a matched sector, with no bound on physical loop corrections.

**One more radiated graviton.** For this same hard process take $k=(1,0,0,1)$ and $e_{xy}=e_{yx}=1/\sqrt2$, other components zero. Use energy $t$ for the soft momentum $tk$. An exact soft family exists by giving the final hard pair total momentum $(\sqrt{s}-t,0,0,-t)$, rest invariant $s'=s-2t\sqrt{s}$ and rest momentum magnitude $(s'-m^2)/(2\sqrt{s'})$. Keep their rest angle $\theta$ and boost the pair and polarization smoothly to the specified total momentum. With hard signs $-K,-p,L,q$ the coefficient of $\mathcal M_4/t$ is

$$
-\frac{\sigma b}{2\sqrt2}\left(1+\frac bE\right)\sin(2\theta).
$$

Both hard gravitons and scalars contribute. The $+\to+$ hard amplitude is nonzero, so the pole is nonzero for generic angle. The soft limit is taken with that angle fixed and away from any additional channel singularity.

## 5. What must survive the return to native dynamics

**Free action.** The discrete action C2 38–84, (2.2–6), and Q 53636–53708 determine more than a frequency on the fixed graph. In unit action and step units, write $x=c_A^2\lambda$ and $P_n=q_n-q_{n-1}$ for an unforced normalized real eigenmode. The incoming discrete Legendre derivative is $P_n$ and the outgoing one gives $P_{n+1}=P_n-xq_n$. Thus

$$
\binom{q_{n+1}}{P_{n+1}}=
\begin{pmatrix}1-x&1\\-x&1\end{pmatrix}\binom{q_n}{P_n},
\qquad
\Omega((q,P),(q',P'))=qP'-Pq'.
$$

The step preserves $\Omega$ by determinant one. On $q_n=a e^{-in\omega}$ the norm $i\Omega(\bar u,u)=2\sin\omega\,|a|^2$ is positive for $0<x<4$. This derives the earlier comparison kernel's normalization $|a|^2=1/(2\sin\omega)$ from (2.5). The zero root has no such oscillator normalization. A second copy and its tensor transformation, or their equivalent, remain necessary. The free result concerns phase space. The trace of any finite-matrix commutator is zero, so exact canonical commutators on the full finite native Hilbert space cannot be inferred.

**Time Shell and U2.** Q 66341–66368 preserves each stipulated projector. A projector onto precisely one graviton across emission would forbid the nonzero process in §4 if its two-graviton final state lay outside that sector. A proposed implementation therefore needs a sector containing the connected channels, or a different justified map between the carriers. In the isometric case (3.435–437) let $V$ map the proposed physical subspace, $U$ be its unitary step and $W$ an independently supplied readable unitary step. Probability agreement for every pure input and every readable effect is equivalent to $WV=e^{i\alpha}VU$ on that subspace. Equality of probabilities gives equality of rank-one density operators, then superpositions of basis vectors make the phase common. The converse follows by conjugation. More generally, if $\|WV-e^{i\alpha}VU\|\le\varepsilon$ in operator norm, telescoping gives error at most $n\varepsilon$ in amplitude norm after $n$ steps, hence at most $2n\varepsilon$ for any single effect bounded between zero and identity. The isometry alone does not supply this test's second operator. A reduced channel needs its own evolution and probability comparison.

**M4.** C3 206–244, 365–418 and 3006–3035 and Q 22821 onward, 23122 onward, 25858, 26080, 66449–66453 give the actual dependency. A12 is the spectral probability postulate. A14 supplies stationary action. T1–T4 assemble the stated field interface conditionally. This calculation uses those hypotheses where applicable and adds the explicit tree prescription. It neither needs nor recovers the missing field L14. The finite-bandwidth theorem of Q 66422–66461 stays in its adopted domain.

**Next decisive comparison.** Ask for matrix elements between the same normalized scalar and two gravitational polarizations, with a clock and momentum dictionary. Compare the full elastic matrix in §4, then its additional soft pole. The test is sensitive to the relative weight of self-coupling and matter coupling. The nonzero result cannot be inferred from the terminal word “graviton,” the path multiplication rule, an unshifted dispersion, or preservation of a projector. A physical source, native interacting generator, constraints and asymptotic or controlled finite-volume comparison remain outstanding. This is a conditional closure of the readable tree calculation, leaving the native M1 and M3 claims open.

## Checks and literature

Run `python reverse_check.py` with SymPy. The script computes the mixed Ricci tensor from the connection, contracts all four diagrams with symbolic $E,b,z$, tests the two-by-two result, checks three pure-gauge replacements, the angular average, soft sum, and discrete symplectic map. The general tree proof is analytic. A finite set of gauge controls does not substitute for that proof.

For context compare [A. Sen, Soft Theorems in Superstring Theory, §§1–3](https://arxiv.org/abs/1702.03934) on soft insertions and [S. Y. Choi, J. S. Shim and H. S. Song, Factorization and polarization in linearized gravity, Eqs. (4.31–32)](https://arxiv.org/abs/hep-th/9411092) on polarized graviton–scalar scattering. These are established gravitational phenomena. The contribution here is the explicit calculation in the framework's stated branch, sign, field basis and proof boundaries. Neither publication supplies an aera History or validates the proposed native realization.

### Independent five-point check

Run `python five_point.py` with NumPy. A second implementation computes the **full** four- and five-point trees for the example in §4, with all common factors $\sigma^{n-2}$ stripped. It uses the Einstein and scalar equations directly, without inserting a soft factor or the four-diagram answer into the recursion. For exactly two scalar leaves, every scalar vertex on a tree has exactly two scalar legs. To see this, the internal scalar subgraph is a forest with two scalar leaves and all other degrees at least two, hence a single path. The graviton subtrees hanging from it are pure gravity. Expand the vacuum Ricci equation in subsets of labeled graviton waves. For each composite momentum $P$, linear harmonic gauge gives $H_S=-2R_{S,\rm nonlinear}/P^2$. Then propagate one scalar through that metric by expanding $(\Box_g-m^2)\phi=0$, omitting the inverse scalar factor at the final, amputated root. Multiplication by $\sqrt{-g}$ does not change the resulting root because the lower-order residuals vanish.

Only as a numerical check take $b=2$, $m=3$, $z=1/2$ in common energy units. The hard $+\to+$ amplitude divided by $\sigma^2$ is $29.47289821$. The exact prediction for $t\mathcal M_5/(\sigma\mathcal M_4)$ tends to $-1.05536549$. Direct evaluation at $t=10^{-1},10^{-3},10^{-5}$ gives $-1.10894868,-1.05594893,-1.05537133$ respectively. All five test energies and the soft pure-gauge controls are recorded in five_point.txt. This tests convergence at one choice of kinematics. The constants here set a test case and do not set physical parameters of aera.
