# When the neighboring impulse first reaches the silent pair

**Decision.** In the signed D2 comparison the neighbor signal reaches the same physical link two updates too late to change the first response. Its first transverse contribution has the opposite sign to the required first correction in the fixed input basis. At the next zero-gap occurrence the residual is still parallel to the same tensor direction. Its magnitude in the same impulse units is strictly larger throughout the portion of the branch not already excluded by Study 18's instability theorem. No waiting time, clock, coupling, amplitude or relaxation rate is fitted.

## 1. Keep the same link and follow both side rows

Use the homogeneous exploratory D2 branch in the GR QMO ER–Time Shell checkpoint §7.1, the three-site reduction in Studies 17–18, and the transported signed stress impulse and metric geometry of Study 34, *silent_link.md* §§1–3. See also Study 28, *dynamics/dynamics.md*, for the distinct question of an opposite-edge signal. QMO 63307–63319 separates this comparison from activated original physics.

Call the impulse cut 0, relabeling the sites cyclically and removing the global field sign. Keep those site names throughout. The order of edge labels is $L,R,O$ at **lag 1**. The physical edge $O$ has zero gap at lags $1,4,7,\dots$. The other zero-gap edges in between are different contacts. Work on the three sites repeated twice, since the drive is identical on opposite copies. In the same aligned input basis as Study 34 write
$$
 B=\begin{pmatrix}b_L\\b_R\\b_O\end{pmatrix}
 =\frac12\begin{pmatrix}-1&\sqrt3\\-1&-\sqrt3\\2&0\end{pmatrix}.
$$
Let $D X$ have entries $X_j-X_{j+1}$ modulo three, $K=DD^T$, $X=H/h$, $R_t=\operatorname{diag}(r_j/u)$ with $u$ the strong amplitude. Then $X_{t,j}=(-1)^t(2,-1,-1)_{j-t}$ and $(R_t)_{jj}=(1,x,1)_{j-t}$. Define
$$
 Z_t=R_t\operatorname{diag}(DX_t)/3,\qquad
 a=1+x-2y,\quad c=2/x-2yx^2,\quad
 b=(1-x)[1+2/x-y(1+x)].
$$
Here $0<x<1$, $y=\nu u^2/I>0$, $b=9c_A^2 h^2/I>0$. The matrix $P_t$ is diagonal with $a$ on strong and $c$ on weak edges. These are the derivatives of the uncoupled-in-space bridge step holding the gap fixed.

Write $U_t$ for the three rows of amplitude variation $\delta(r/u)$ and $V_t=D\delta X_t$, removing the same impulse factor on both arrays so that $U_1=R_0B$. The initial values are $U_0=V_0=V_1=0$. Differentiating D2 gives
$$
 U_{t+1}=P_tU_t-U_{t-1}-\tfrac{2b}{3}Z_t V_t,\qquad
 V_{t+1}=(2I_3-KR_t^2/3)V_t-V_{t-1}-2KZ_t U_t .
$$
The normalized weight rows are $Q_t=R_tU_t$ after removing the common factor 2 from differentiating the square. Thus $Q_1$ has rows $b_L,x b_R,x b_O$, exactly the input of the earlier test. This is a linear response on the moving nonlinear reference, with no restart.

## 2. The first nonlocal term

The row at the fixed contact $O$ obeys
$$
 U_{1,O}=b_O,\quad U_{2,O}=c b_O,\quad
 U_{3,O}=(ac-1)b_O+\frac{4b}{3}(-b_L+x b_R).
$$
Indeed $V_2=-2KZ_1U_1$ and $Z_1=\operatorname{diag}(1,-1,0)$, $Z_2=\operatorname{diag}(0,-1,1)$. Both intermediate sites are required. The transverse component at lag 3 is $-2\sqrt3\,b(1+x)/3<0$ in the fixed input coordinates. The missing component at lag 1 was $+\sqrt3(1-x)/2>0$. No such component enters $O$ through this path at lag 1 or 2. A delayed response is a different entry of the retarded kernel. Its sign alone would not decide a later equal-gain test.

## 3. A direction fixed by reflection at every silent return

For $k=1\bmod 3$ the source-frame adjustment and observing geometry are the same as at lag 1. Let $H_k=2B^T Q_k$ denote the normalized two-component metric response here, distinct from the scalar field. Write $\ell_k,r_k,o_k$ for the rows of $Q_k$. The signed change required on $o_k$ alone to enforce the orientation-preserving equal-gain equation with the **actual** side rows is
$$
 e_k=\tfrac12\big((H_k)_{22}-(H_k)_{11},\;-(H_k)_{12}-(H_k)_{21}\big).
$$
This is the difference between the required and existing rows. A vanishing result would still require checking nonzero absolute amplitude and physical screen orientation.

On the exact repeating comparison the joint space and time reflection maps site $j$ at $t$ to $k-j$ at $k-t$, with scalar field sign $(-1)^k$. It maps edge $j$ to $k-j-1$, thus on the triple the edge permutation $T$ fixes $L$ and swaps $R,O$. The recorded strengths are unchanged under this substitution. In mass-normalized coordinates the tangent step is $q_{t+1}=A_t q_t-q_{t-1}$ with $A_t$ symmetric, twice the identity minus the potential Hessian. The reflection just described is an orthogonal involution $P$ with $A_{k-t}=P A_t P^T$, from the squared field gaps and the identical bridge potentials.

The map from displacement at 1 with zero lag-0 displacement to displacement at $k$ transposes when the list $A_1,\ldots,A_{k-1}$ is reversed. To see this, expand the recurrence by covering that list with singles and adjacent pairs. A single contributes its matrix and a pair contributes $-I$, multiplying in reverse time order. Transposition reverses each term. Thus the bridge-to-bridge block $G$ satisfies $G=T G^T T^T$. Its normalization is unchanged because the bridge inertia is common. Now $H_k=2B^T R_k G R_0 B$, $R_k=T R_0 T^T$, and $TB=BS$ for $S=2b_L^T b_L-I_2$. Consequently $H_k=S H_k^T S$, which gives
$$
 (H_k)_{12}+(H_k)_{21}=\sqrt3\,[(H_k)_{11}-(H_k)_{22}],
 \qquad \boxed{e_k=[(H_k)_{11}-(H_k)_{22}]\,b_R.}
$$
The direction of the discrepancy is therefore protected by the reflection geometry on this branch. The sign and magnitude require dynamics.

## 4. The next return cannot cure the split on the potentially stable branch

At lag 1 the scalar multiplying $b_R$ is $-(1-x)$. At lag 4 it is $(1-x)F(x,y)$. The following formulas specify the entire cubic $F$ without a long expanded polynomial. Set
$$
 d=1+x-2y,\quad f=2/x-2yx^2,\quad
 9(1-x)F =
 -9d^2f(1-x)-12dbx(2x+1)-9d(x-2)
 +12bf(2x+1)-4b(x^4-2x^3+6x^2+5x-10)-9fx.
$$
This follows from $U_4=(P_3P_2P_1-P_3-P_1)U_1-(2b/3)(P_3 Z_2V_2+Z_3V_3)$ and the metric projection. In particular, both side responses are allowed to evolve.

For $x^3 y\ge1$ and $b>0$ we have $x^{-3}\le y<(x+2)/(x(1+x))$. Wherever this interval is nonempty,
$$
 F_{yyy}=48x^2,\qquad
 F_{yy}(x,x^{-3})=\frac{16(x-1)(2x^4-5x^2-6x-6)}{3x}>0 .
$$
So the maximum of $F$ over the closed interval is at an endpoint. For an exact sign certificate put $x=t/(1+t)$, $t>0$. The numerators of $-1-F$ at those two endpoints over the denominators $9t^5(t+1)^4$ and $t^3(t+1)^3(2t+1)^3$ respectively have descending coefficients
$$
 (54,75,1137,4687,8243,7886,4470,1516,288,24),
 \quad (72,336,816,1982,3873,4730,3447,1466,336,32).
$$
Every coefficient is positive. Thus
$$
 \boxed{F<-1,\qquad e_4=F(1-x)b_R,\qquad |e_4|>|e_1| .}
$$
The comparison is in the same absolute impulse units. It does not assert an increasing fractional anisotropy, monotone growth at later returns or a general stability result. Study 18 already excludes nonlinear Lyapunov stability for $x^3y\le1$. The inequality above includes the equality boundary but assumes no stability anywhere. An earlier perturbation of a different kind or a genuinely new native input can obey a different kernel. A delayed signal from a prior impulse cannot repair the first response to an independently varied current impulse.

[The exact checker](delay_check.py) verifies the geometry of all 57 relevant observation windows on the [108 input rows](input/joint_history.csv), including 17 first silent observations and 14 next returns. It verifies the impulse algebra symbolically. No observed stress impulses, physical clock calibration, native gate order or quantum state are imputed to the table.
