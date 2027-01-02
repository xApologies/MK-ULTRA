# Can two ER variations produce two independent polarizations?

This calculation extends the single-tensor orientation average in aera R19, §§34.1824–27 and 34.1832, PDF pp. 3504–3507, 3512–3513. It gives a test of two candidate responses. It does not assume the model can generate those responses.

Take two real symmetric trace-free tensors $A,B$ in the same physical frame at the same point on one History. For example, if the edge moment of (34.2468) is admitted as a **diagnostic**, take its first variations along two independently allowed directions. When geometry also varies, the derivative is

$$
\delta C_{2,0}=\operatorname{STF}\sum_e
 [\delta L_e\,n_en_e^T + L_e(\delta n_e\,n_e^T+n_e\,\delta n_e^T)] .
$$

Here STF removes the trace of a symmetric tensor. Reversing a single edge unit vector leaves its dyad unchanged. The moment by itself cannot convert a sign flip into a strength change. A response may still enter through actual weight changes or changes of the unoriented edge axes. For a physical metric claim use the corresponding actual metric variations, in the observer's spatial frame, and justify their relation to this moment.

For a common unit propagation direction $n$, put $P=I-nn^T$, $T_nA=PAP-P\,\mathrm{tr}(PAP)/2$. Define the squared area

$$
D(n)=\|T_nA\|_F^2\|T_nB\|_F^2-\langle T_nA,T_nB\rangle_F^2 .
$$

**At the physical direction, two-dimensional response is equivalent to $D(n)>0$.** This is an instantaneous linear rank test. It does not prove propagation, a helicity intertwiner, a quantum commutator or a common causal cone. A nonzero individual response can occur twice along the same line.

## Exact average and blind directions

With uniform probability measure on the unit sphere,

$$
\mathbb E D=\frac{\|A\|_F^2\|B\|_F^2-\langle A,B\rangle_F^2}{35}
           +\frac{2}{21}\|AB-BA\|_F^2.
$$

The coefficients are geometric. No averaging law for native activation is assumed. In particular, two independent fixed inputs have positive response area for almost every direction because $D$ is real analytic and its average is positive. There is nevertheless at least one blind direction for **every** fixed pair. For instance, take $A=\operatorname{diag}(1,-1,0)$ and $B=A+\operatorname{diag}(1,1,-2)$. Their average area squared is $12/35$, yet $T_zA=T_zB=A$.

### Derivation

Let $K=AB-BA$ and $c=(K_{23},K_{31},K_{12})$. In a positively oriented orthonormal frame $(u,v,n)$, the transverse blocks of $T_nA,T_nB$ are trace-free symmetric $2\times2$ matrices. Their Frobenius Gram determinant is the square of the $uv$ commutator entry, unchanged by subtracting either transverse trace. Expanding $[PAP,PBP]_{uv}$ gives

$$
D(n)=[n\cdot c-F(n)]^2,\qquad F(n)=n\cdot(An\times Bn).
$$

The bracket is continuous and odd under $n\mapsto-n$. Along any path joining opposite directions it vanishes somewhere. This proves the blind-direction statement for a fixed pair independent of $n$.

The second and fourth moments of a uniform unit vector give
$\mathbb E(n\cdot c)^2=|c|^2/3$ and $\mathbb E[(n\cdot c)F]=|c|^2/15$. To evaluate the sixth moment diagonalize $A=\operatorname{diag}(a,b,d)$ with $a+b+d=0$. Write $n=(x,y,z)$. Then

$$
F=[(d-b)B_{11}+(a-d)B_{22}+(b-a)B_{33}]xyz
 + B_{12}z[(d-b)y^2+(a-d)x^2] + \text{the other two cyclic off-diagonal terms}.
$$

The four blocks have distinct parity so the cross terms integrate to zero. Use $\mathbb E x^2y^2z^2=1/105$ and $\mathbb E x^4z^2=3/105$. The diagonal coefficient squared is $3(\|A\|^2\|\mathrm{diag}(B)\|^2-\langle A,B\rangle^2)$. The coefficient of $B_{12}^2$ in $105\,\mathbb E F^2$ is $6\|A\|^2-(a-b)^2$, with cyclic counterparts. Summing gives

$$
105\,\mathbb E F^2=3(\|A\|^2\|B\|^2-\langle A,B\rangle^2)-|c|^2.
$$

Insert these moments into $D(n)$ and use $2|c|^2=\|K\|_F^2$. The independent symbolic verification in verify_tt_area.py checks all 55 entries of the symmetric bilinear form on the ten-dimensional exterior square of the five-dimensional input space, using exact rational sphere moments.

## Test across re-resolution

Transport the original two allowed perturbations through the **same** evolution and readout. Evaluate $D_j(n_j)$ after each re-resolution with the physical direction determined independently at that step. At a differentiable stage, a loss of rank in the full propagated perturbations cannot be undone by later linear maps. A loss only in the observed projection may be temporary if unobserved variables still distinguish the states. Positivity at every sampled step does not supply a uniform lower bound over arbitrarily long histories. At a discrete branch change, use actual admissible histories and finite differences, and do not infer a derivative through a discontinuity.

## What would guarantee both polarizations in every direction?

Suppose a fixed linear space $U\subseteq V=\operatorname{Sym}_0(\mathbb R^3)$ describes the **accessible** instantaneous responses. The propagation direction varies independently of this space. Write $H_n=T_n V$ and $P_U$ for orthogonal projection onto $U$. Then

$$
T_n U=H_n\quad\text{for every } n
\quad\Longleftrightarrow\quad
\det C\ne0\quad\text{for every nonzero }C\in U^\perp.
$$

Indeed, a missing polarization is a nonzero $C\in H_n$ orthogonal to the projected image. Since $T_n$ is orthogonal this is equivalent to $C\in U^\perp$ and $Cn=0$. Taking the union over directions proves the criterion.

If $\dim U^\perp\ge 2$, the odd continuous function $\det C$ on its unit sphere must vanish somewhere along a path from a matrix to its negative. Thus **four independent tensor responses are necessary for full coverage of every direction** under this fixed-space hypothesis. Four suffice exactly when the one excluded tensor is invertible. Five always suffice. These counts are dimensions of an upstream response space. The transverse radiative plane still has two dimensions. In a model selecting only particular directions, or with a direction-dependent space $U(n)$, the relevant test is just $U(n)^\perp\cap H_n=\{0\}$ at the actual directions.

There is also a sharp conditioning test in the four-dimensional case. If $U^\perp=\operatorname{span}\{C\}$ and $C\ne 0$, the operator $T_nP_U T_n$ on $H_n$ is the identity minus the rank-at-most-one operator $(T_nC)\otimes(T_nC)/\|C\|_F^2$. Its smaller eigenvalue is the squared smaller output singular value, allowing zero. Write $a\le b\le d$ for the eigenvalues of $C$. The gap of the two eigenvalues of any planar compression is at most $d-a$, attained on the plane of the extreme eigenvectors. The squared TT norm is half that squared gap. Thus

$$
\min_n\lambda_{\min}\big((T_n P_U T_n)|_{H_n}\big)
=1-\frac{(d-a)^2}{2\|C\|_F^2}
=\frac{3b^2}{2\|C\|_F^2}.
$$

The last equality uses $a+b+d=0$. For example, excluding $\operatorname{diag}(1,1,-2)$ gives a uniform lower bound of $1/4$ in this geometry. This example does not assert that native ER selects that tensor. The bound uses the Frobenius norm on accessible tensors. The input-to-tensor map must separately retain rank and conditioning before any claim about physical amplitudes or long-time stability.

## The saved six-site History

The file input/joint_history.csv has 18 cuts and six sites per cut. Let $j$ index the site, $t$ the cut, $Z$ the integer angle in sixths of a turn and $\omega=e^{2\pi i/3}$. Read the continuity integers in units of $1/36$. All 108 rows obey

$$
 Z_{tj}\equiv-t-2j\pmod 6,\qquad
 C^{\rm in}_{tj}=\frac29-\frac{Q_{tj}}{12},\qquad
 C^{\rm out}_{tj}=\frac29-\frac{Q_{t,j-1}}{12}.
$$

Each of the 17 recorded transitions has $Q_{t+1,j}=Q_{t,j-1}$ and $C^{\rm in}_{t+1,j}=C^{\rm out}_{tj}$. No periodic continuation beyond the data is needed for these checks. In the two-level parametrization $R=x+(1-x)Q$, $x\ne1$, either field predicts the other **on this orbit**. This is a reversible relation between tabulated values. It cannot establish whether the pre-firing propensity reads the continuity field. One would need a second admissible history that breaks the collinearity, or an independent evaluation of the propensity on its full domain.

Consider the diagnostic complex moment of the recorded angles

$$
 U_t(L)=\sum_j L_{tj}\,\omega^{Z_{tj}}=\omega^{-t}\sum_j L_{tj}\,\omega^j.
$$

The first expression uses twice the recorded angle, as appropriate for a planar dyad. The second isolates the distinction between the recorded angular frame and a fixed-site Fourier coefficient. Their relative phase changes by a third of a turn per update. Exact summation gives

$$
 U_t(C^{\rm in})=\omega/6,\quad U_t(C^{\rm out})=\omega^2/6,\quad
 U_t(Q)=-2\omega,\quad U_t(H/h)=6(-1)^t.
$$

To interpret this as a geometric diagnostic only, assign each recorded angle the unit vector $(\cos(\pi Z/3),\sin(\pi Z/3),0)$. Form the dyadic moment as in R19 (34.2468), with weights given by the incoming or outgoing continuity. These are site weights used to test the geometry. An identification with physical edges or a metric source would require separate proof. The TT block along $z$ is $\tfrac12\begin{pmatrix}\Re U&\Im U\\ \Im U&-\Re U\end{pmatrix}$. The two moments therefore give

$$
 D(z)=\tfrac14\left[\Im\left(\overline{U_t(C^{\rm in})}\,U_t(C^{\rm out})\right)\right]^2
 =\frac1{6912}.
$$

The two measured blocks at a cut are noncollinear, but $U_t(C^{\rm out})=\omega U_t(C^{\rm in})$ exactly. This is one deterministic pair of successive readouts. A proof of two independently variable modes requires two admissible perturbations at the same cut. Moreover, the continuity moments are constant in the recorded angular frame even though the corresponding fixed-site coefficients rotate. A physical propagation claim needs the observer's frame transport. The script verify_spin_history.py checks all these data identities with exact integer and rational arithmetic.
