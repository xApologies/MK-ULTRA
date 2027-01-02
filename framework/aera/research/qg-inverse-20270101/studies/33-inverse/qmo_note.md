# Reverse matching of the quantum response on one ER History

**Result.** The D2 comparison admits an exact nonlinear unitary realization on real coordinates. Its moving six-cycle has a finite quantum realization of its **linearized** two-time response. Yet that same response fails the stationary vacuum test with the natural fixed field probe. This specifies which identification must change before using a free graviton residue on that History. No value of an unknown coupling was chosen.

## 1. What the reversible map supplies

The [canonical QMO](https://github.com/xApologies/MK-ULTRA/blob/e8773796e4f7c1cd7d38c2bfd5de85ea5d0b6c93/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L63185-L63272) gives the source and metric contracts

$$
q_*=\mathcal R_C[\delta C_m+F_g(q_*)],\qquad
h=\Pi_T(q_*),\qquad g=\bar g+h.
$$

With $P_{\rm MK}$ the readout including matter and domain data, $I=L_D P_{\rm MK}$, $\rho_D L_D=1_D$, and $\rho_{\rm out}C_G I=C_{\rm GR}P_{\rm MK}$ for supported finite tensor expressions. One can transport a matched smooth solution and its residuals both ways. The inverse returns the represented data. Distinct microscopic Histories could have the same readout. The optional mode inverse $S^\dagger$ holds on $\operatorname{Im} S$ only. The exact-GR branch separately requires $G[g]+\Lambda g-\kappa T=0$, $\nabla_\mu T^{\mu\nu}=0$ and $\Delta_{\rm MK43}=0$ with independent matter.

The [executable fixture](https://github.com/xApologies/MK-ULTRA/blob/e8773796e4f7c1cd7d38c2bfd5de85ea5d0b6c93/api/gr-qmo/tests/test_installation.py#L19-L50) explicitly requires successful translation **and a failed vacuum field equation** for $g=\operatorname{diag}(-1,1,(1+z^2)^2,1)$, $T=0$, $\Lambda=0$. The companion check derives $\mathcal R=-4/(1+z^2)$ and $G_{tt}=-2/(1+z^2)$ independently. The fixture rejects a missing native callback. It also tests a supplied mode isometry and feedback derivative. This is a useful control for any claim based solely on a round trip.

Work backwards by matching the source derivative $D\Pi_T(1-B_*DF_g)^{-1}B_*$, $B_*=D\mathcal R_C$, to the **independent** quantum retarded response with the same source, projection, time units, gauge and boundary data. This derivative presupposes differentiability, invertibility and no omitted explicit dependence. An algebraic inverse alone does not select retarded boundary conditions.

## 2. Nonlinear quantization of the comparison update

Use [study 28, exact finite change](https://github.com/xApologies/MK-ULTRA/blob/e8773796e4f7c1cd7d38c2bfd5de85ea5d0b6c93/framework/aera/research/er-continuation-20270101/studies/28-neighbor/dynamics/dynamics.md#L5-L14) and the [QMO status of edge dynamics](https://github.com/xApologies/MK-ULTRA/blob/e8773796e4f7c1cd7d38c2bfd5de85ea5d0b6c93/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L63305-L63319). This is exploratory unforced D2. Its synchronization with actual activation is an additional hypothesis.

Write $X=H/h$, $R=r/u$, $(BX)_j=X_j-X_{j+1}$ on the six-cycle, $g=BX$ in this section. Products on edges are componentwise. The existing branch has $c_A^2u^2=1/3$, $y=\nu u^2/I>0$, $A=2+\nu r_*^2/I=2/x+yx^2$, $C=c_A^2h^2/I=(A-y-1-x)/9>0$, $0<x<1$. The updates are

$$
X^+=2X-X^- - B^T(R^2g)/3,\qquad
R^+=(A-yR^2-Cg^2)R-R^-.
$$

Matching the mixed derivatives fixes the relative coordinate scale. With $\rho=R/\sqrt{3C}$ and $q=(X,\rho)$ define

$$
V(q)=\sum_e\left[\frac C2\rho_e^2(BX)_e^2+
\frac{2-A}2\rho_e^2+\frac{3Cy}4\rho_e^4\right].
$$

Both equations become $q^+=2q-q^- -\nabla V(q)$. In the **signed, unrestricted real-coordinate extension** on $L^2(\mathbb R^{12})$, let $p=-i\eta\nabla_q$ where $\eta$ denotes the quantum phase scale in the chosen action units. Its physical normalization is left unspecified. With one update as the time unit,

$$
U=\exp[-i p^Tp/(2\eta)]\exp[-i V(q)/\eta].
$$

The position and momentum multipliers are unitary and preserve Schwartz space in both directions. Conjugation by $U$ gives $p^+=p-\nabla V(q)$, $q^+=q+p^+$. Thus $p=q-q^-$ and the nonlinear operator recurrence holds on this common domain. Equal-time coordinates commute. There is no replacement of an expectation of a product by a product of expectations.

This construction uses an infinite-dimensional carrier. It gives neither a half-line boundary rule for $R$ nor a finite native representation, positive continuous-time generator, invariant vacuum, energy bound, secular stability, or closure of the interacting gravitational sector. See [QMO U1–U3 and constraints](https://github.com/xApologies/MK-ULTRA/blob/e8773796e4f7c1cd7d38c2bfd5de85ea5d0b6c93/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L66319-L66461).

## 3. A three-lag reverse test for stationary radiation

Assume centered Hermitian probes, identical source and observation normalization, a stationary vacuum and a finite set of coupled excitation phases $0<\omega<\pi$ per update. Assume the sampled correlations have the stated conjugate symmetry, with no aliased negative frequencies or extra direct source terms in the measured lags. For $n>0$,

$$
W_n=\eta^{-1}\langle Q(n)Q(0)^T\rangle
=\sum_\omega e^{-in\omega}M_\omega,\qquad
W_{-n}=W_n^\dagger,\quad M_\omega=M_\omega^\dagger\succeq0.
$$

The normalized impulse is $K_{n,ab}=i\langle[Q_a(n),Q_b(0)]\rangle/\eta=-2\operatorname{Im} W_{n,ab}$. Its **symmetric part** $D_n=(K_n+K_n^T)/2$ obeys

$$
D_n=\sum_\omega U_{n-1}(z_\omega)B_\omega,\qquad
z_\omega=\cos\omega,\qquad B_\omega=2\sin\omega\,\operatorname{Re}M_\omega\succeq0
$$

where $U_j$ are Chebyshev polynomials of the second kind. The imaginary skew parts contribute to the antisymmetric response. Using $1,2z,4z^2-1$,

$$
\begin{pmatrix}D_1&D_2/2\\D_2/2&(D_3+D_1)/4\end{pmatrix}
=\sum_\omega\begin{pmatrix} I\\ z_\omega I\end{pmatrix} B_\omega(I,\ z_\omega I)\succeq0.
$$

All $D_n$ vanish on $\ker D_1$. On its support the Schur complement requires

$$
E=D_3+D_1-D_2D_1^{-1}D_2\succeq0.
$$

Use the pseudoinverse on the original space. To see what equality buys, stack the blocks $B_\omega^{1/2}D_1^{-1/2}$ into an isometry $J$ on that support. Let $Z=\bigoplus_\omega z_\omega I$ and $P=J^TZJ=D_1^{-1/2}D_2D_1^{-1/2}/2$. Then

$$
D_1^{-1/2} E D_1^{-1/2}/4=J^TZ(I-JJ^T)ZJ.
$$

Thus $\operatorname{rank}E$ counts independent residual directions of $ZJ$ outside $\operatorname{Im}J$, without counting particles. Equality $E=0$ implies $ZJ=JP$. Consequently **every** later symmetric response is fixed under the spectral hypotheses,

$$
D_n=D_1^{1/2}U_{n-1}(P)D_1^{1/2}.
$$

In the stronger case of **real residues**, $K_n=D_n$ and the aggregate coupled weight at each phase is uniquely $M_\omega=D_1^{1/2}\Pi_P(z_\omega)D_1^{1/2}/(2\sin\omega)$ where $\Pi_P$ is a spectral projector. In the complex case only the real part is recovered this way. Endpoints $0,\pi$ are invisible to the symmetric sine test. The corresponding unit-impulse recurrences grow as $n$ or $(-1)^{n-1}n$, which a bounded finite stationary correlator cannot supply.

For the [earlier positive fixed-graph branch](https://github.com/xApologies/MK-ULTRA/blob/e8773796e4f7c1cd7d38c2bfd5de85ea5d0b6c93/framework/aera/research/er-history-20270101/studies/origins/01_New_results/C_Quantum/quantum_branch.md), $G=c_A^2L_{\rm ER}$ with $0<G<4I$, the normalized triple $I,\,2I-G,\,(2I-G)^2-I$ saturates the test with $P=I-G/2$. A physical derivation needs the three responses measured or derived from independent native inputs. A successful scalar test cannot establish two transverse polarizations.

## 4. What happens on the recorded moving solution

Use the [joint History](https://github.com/xApologies/MK-ULTRA/blob/e8773796e4f7c1cd7d38c2bfd5de85ea5d0b6c93/framework/aera/research/er-history-20270101/studies/18-nonlinear/input/joint_history.csv) at 18 cuts. The table gives $X_{n,j}=(-1)^n(2,-1,-1)_{(j-n)\bmod3}$ and $R_{n,e}=x$ on the silent bond type, $1$ elsewhere. Define $F_n=2I-B^T\operatorname{diag}(R_n^2)B/3$, $D'_n=\operatorname{diag}(R_ng_n)$. Apply a field impulse $\delta X_{t+1}=v$ with $\delta R_{t+1}=0$ and no variation through $t$. This tests a particular conjugate field source. It does not assume the source is the physical stress coupling.

The first three field tangent maps are

$$
K_1=I,\quad K_2=F_{t+1},\qquad
K_3=F_{t+2}F_{t+1}-I+\tfrac{4C}3B^TD'_{t+2}D'_{t+1}B.
$$

The last term follows from $\delta R_{t+2}=-2C D'_{t+1}Bv$. Choose $v=X_t/\sqrt{12}$ and keep it **fixed within the window**. Each bond is silent once per three cuts, so $D'_{t+2}D'_{t+1}Bv=0$. Full first-order backreaction cancels in this probe at that lag. Direct substitution in all 15 available windows gives $r_j=v^TK_jv$,

$$
r_1=1,\qquad r_2=(3-x^2)/2,\qquad r_3=(1-x^2)(7-x^2)/6,
$$

$$
\boxed{r_1(r_3+r_1)-r_2^2=-\frac{(1-x^2)^2}{12}<0.}
$$

This contradicts the scalar principal compression of the stationary positive-band test even allowing other hidden modes. Independently, keep $v=X_0/\sqrt{12}$ **across all starts**. Then $v^TF_{t+1}v$ equals $(3-x^2)/2$ at $t=0$ and $1$ at $t=2$. No stationary fixed-probe model can realize both, even allowing aliases. The contrast disappears at the excluded homogeneous limit $x=1$.

### Following the circulating field

Can the obstruction be removed by following the pattern? Put $(Sv)_j=v_{j-1}$, $T=-S$, and use the orthonormal field frame

$$
P_0=\left(X_0/\sqrt{12},\ (X_1+X_2)/6\right),\qquad P_t=T^tP_0 .
$$

This spans the entire repeating, mean-zero field plane. Since $X_{n+1}=TX_n$ and $R_{n+1}=SR_n$, the step linearizations transform by conjugation under $\operatorname{diag}(T,S)$ on the field and bridge coordinates. Thus $\widetilde K_j=P_{t+j}^TK_jP_t$ depends on lag alone. This is a stationary tangent response in the signed moving frame.

With $z=x^2$ in this calculation and $\widetilde D_j$ the symmetric part, all 15 windows give

$$
\widetilde D_1=I/2,\qquad
\widetilde D_2=\operatorname{diag}((z-2)/2,-(z+2)/6),\qquad
\widetilde E=\operatorname{diag}\left(-2(1-z)(4-z)/3,-24C\right).
$$

Both Schur entries are negative. The second one comes from the dynamical bridge response. For **every real unit vector** $a$ in this frame, put $p=a_1^2$, $r_j=a^T\widetilde K_j a$. The scalar obstruction simplifies to

$$
\boxed{r_1(r_3+r_1)-r_2^2
=-\frac{p(1-z)\big[8+z+4p(1-z)\big]}9-12C(1-p)<0.}
$$

The signed shift restores stationarity but cannot restore a vacuum spectrum confined to the positive band for this source and detector pair. A change to a moving frame can itself shift frequencies outside that band. The plane tested here consists of scalar field profiles. Its identification with a physical TT screen would need proof.

These are obstructions to matching the moving **classical tangent** response to a stationary same-probe positive-band quantum kernel. They do not apply automatically to another physical transporter, a different source, or the full nonlinear quantum expectation. A new readout would have to follow from the existing coupling.

## 5. A positive two-time realization on the same cuts

Linearize §2 about the recorded solution in orthonormal coordinates, removing the spatially constant field direction if desired. Write $y_{n+1}=M_n y_n-y_{n-1}$ with real symmetric $M_n=2I-\nabla^2 V(q_n)$ in the retained invariant subspace of dimension $d$. There are $d=11$ coordinates retaining all six bridge variables and five field differences, or $d=5$ on the opposite-site repeating subspace with the field mean removed. Simultaneous translation by three sites commutes with the Hessian there.

Set $L_0=(I,0)$, $L_1=(0,I)$, $L_{n+1}=M_n L_n-L_{n-1}$, stack all $L_n$ as $L$, and define

$$
\mathcal J=L\begin{pmatrix}0&-I\\ I&0\end{pmatrix}L^T,\qquad
W=(\sqrt{-\mathcal J^2}-i\mathcal J)/2.
$$

The step $(a,b)\mapsto(b,M_nb-a)$ preserves the displayed antisymmetric pairing. Hence $\mathcal J_{mm}=0$ and $\mathcal J_{m+1,m}=I$. Forward recursion gives exactly the retarded tangent response for every later cut. The first two row blocks imply $\operatorname{rank}\mathcal J=2d$. Each nonzero real skew-normal block of $\mathcal J$ with singular value $\sigma$ yields eigenvalues $0,\sigma$ for $W$, so $W\succeq0$, $\operatorname{rank}W=d$ and $-2\operatorname{Im} W=\mathcal J$. Its range is in the complexified column space of $L$, so the tangent recursion holds in both arguments.

Factor $W=F^\dagger F$ with columns $f_i\in\mathbb C^d$ indexed by cut and coordinate. In $\mathbb C|0\rangle\oplus\mathbb C^d$ set

$$
Q_i=\sqrt{\eta}\bigl(|f_i\rangle\langle0|+|0\rangle\langle f_i|\bigr).
$$

Then $\langle0|Q_iQ_j|0\rangle/\eta=W_{ij}$ and the real linear recursion holds as an operator identity. The dimension $d+1$ is minimal for centered probes and a pure reference vector realizing this **full** response, since $\operatorname{rank}(\operatorname{Im}W)\le2\operatorname{rank}W$ and each $Q_i|0\rangle$ is orthogonal to $|0\rangle$. This realizes commutators in expectation only. The covariance depends on the supplied window. These are time-indexed observables, with no assertion of a common stationary generator or a finite nonlinear canonical algebra.

**Next falsifiable comparison.** Compute the independently sourced native retarded derivative on this History, including its two transported screen components and bridge variations. Compare both cut arguments, the equal-cut normalization, and the rank of the observable response with the projected $\mathcal J$. The stationary test applies only after the actual source and detector convention yields stationarity. Requiring the complete stress, constraints and nonlinear self-coupling remains a separate step.

## Reproduction

Run `python -I -B -X utf8 qmo_check.py` with Python 3 and SymPy beside `input/joint_history.csv`. It checks the potential derivatives, a general two-coordinate step pairing, a skew-normal covariance block, the spectral moment identity, all 108 profile rows, the two D2 recurrences at every interior cut, the fixed and signed moving probes and the independent synthetic curvature calculation. The operator-domain and general rank proofs are analytic. The script does not run the entire repository installation suite.

