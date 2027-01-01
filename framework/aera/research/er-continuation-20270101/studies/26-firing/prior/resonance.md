# A nonlinear instability inside the linearly oscillatory region

**Result.** In the homogeneous unforced six-cycle D2 comparison there is a curve of parameter pairs with $x^3y>1$ on which all eleven reduced pairs of linear multipliers are distinct and on the unit circle. Nevertheless, arbitrarily small perturbations of the circulating orbit leave a fixed small neighborhood. The mechanism is an exact internal resonance between a perturbation odd under a shift of three sites and an even perturbation. The nonlinear force adds coherently on successive updates. No external drive, intervention, damping or response coefficient is used.

This disproves Lyapunov stability of the circulating solution **as a claim over the entire simple elliptic region**. It gives local departure, with positive bridges through first exit. It leaves long-time boundedness after exit, the fate of nonresonant initial conditions at other parameters and the actual native History unresolved. The older invariant tori require nonresonance and remain compatible with the result. Restricting the allowed perturbations to two identical triples would exclude this mechanism.

## 1. The exact map and the two modes

Use [MK-ULTRA REPORT.md §7.1, lines 236–265](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/checkpoints/expanded/MKUltra_ER_TimeShell_Integration_v0_1/REPORT.md#L236-L265), with the exploratory scope in [GR_QMO_API_CURRENT_CANONICAL.md lines 63307–63319](https://github.com/xApologies/MK-ULTRA/blob/b64366b63976aba49dfb657ad3d87b3bd4ddfe14/api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md#L63307-L63319). The prior aera_ER_Nonlinear_Stability.zip, instability.md and frequencies.md, treated the threshold and full linear spectrum. The prior aera_ER_Return.zip, stability.md, studied invariant tori. We specify the needed formulas here.

Let $u,h>0$ denote the strong bridge amplitude and field scale, I the common inertia. Use coordinates $X=H/(u\sqrt I)$ and $R=r/u$ to make the kinetic metric the identity. Define
$$
0<x<1,\quad c_A^2u^2=1/3,\quad y=\nu u^2/I>0,\quad
\beta=r_*^2/u^2=x^2+2(1-x)/(xy),\quad
b=9c_A^2 h^2/I=(1-x)[1+2/x-y(1+x)]>0 .
$$
The reference fixes these relations by substitution. With P the one-site shift, $D=1-P^T$, $M=\operatorname{diag}(-P,P)$, each physical position is $M^n U$ where U repeats $\sqrt{b/3}(2,-1,-1)$ twice in X and $(1,x,1)$ twice in R. Set the field mean and mean velocity to zero. In the moving frame, using the appropriate power of M for each slice, the fixed point is $(U,U)$ and the map is
$$
F(v,w)=(M^T[2v-\nabla V(v)-M^Tw],v),\quad
V(X,R)=\sum_j\left(\frac{R_j^2(DX)_j^2}{6}
+\frac{y}{4}(R_j^2-\beta)^2\right).
$$
The shift by three sites commutes with the linearization. In each parity $s=\pm1$, replace P by $P_s(a,b',c)=(sc,a,b')$ on one triple and write $D_s,M_s$ accordingly. The pencil for a multiplier z and position eigenvector q is
$$
 Q_s(z)=zM_s+z^{-1}M_s^T+G_s-2\mathbf1,\quad
 G_s=\begin{pmatrix}
 D_s^T\operatorname{diag}(1,x^2,1)D_s/3 &
 2\sqrt{b/3}\,D_s^T\operatorname{diag}(1,0,-1)\\
 2\sqrt{b/3}\,\operatorname{diag}(1,0,-1)D_s &
 \operatorname{diag}(1-x+2y,2yx^2-2(1-x)/x,1-x+2y)
 \end{pmatrix}.
$$
Here $\mathbf1$ is the identity matrix. This follows by differentiating V at U. Use $t=z+z^{-1}$. Transposition makes $\det(M_s)\det Q_s$ polynomial in t of degree six. Divide out $t+2$ in the even sector for the excluded uniform mode. Denote the resulting monic polynomials by $f_+,f_-$. For the full position vector, repeat the two halves of q with parity s. Then $E_z=(q,z^{-1}q)$ is an eigenvector in the two-slice representation.

The new test requires simple distinct real roots in $(-2,2)$ and two unit multipliers $\mu,\eta$ selected from the odd and even sectors with
$$
 \mu^2\eta=1,\qquad
 \kappa_\mu=\operatorname{Im}(\mu q^\dagger M q)>0,\qquad
 \kappa_\eta=\operatorname{Im}(\eta p^\dagger M p)>0,\qquad
 S=V'''(U)[q,q,p]\ne0 .
$$
Here q and p are the corresponding full position eigenvectors. The third derivative is complex multilinear. Require that the only unit-multiplier triples with product one are this triple, its conjugate and permutations. Section 4 supplies an exact existence certificate for the simultaneous conditions.

## 2. Why the force reinforces the two modes

The moving map preserves the skew form
$$
 \Omega((v,w),(a,d))=(M^Tw)^Ta-v^TM^Td .
$$
This follows by substitution using the symmetric Hessian. Hence $\Omega(\bar E_z,E_z)=2i\kappa_z$ and the pairing between two eigenvectors vanishes unless their multipliers multiply to one. The coordinate of a variation along $E_z$ is its pairing against $\bar E_z$ divided by $2i\kappa_z$.

For a position variation $\xi$, the quadratic output has first component $-M^T V'''(U)[\xi,\xi,\cdot]/2$ and second component zero. Its projection on $E_\mu$ is $i\mu V'''(U)[\bar q,\xi,\xi]/(4\kappa_\mu)$. In eigenvector coordinates a quadratic substitution removes each nonresonant quadratic monomial by division by the product of the two input multipliers minus the output multiplier. The substitution is tangent to the identity, respects complex conjugacy and is locally invertible. The retained resonant projections are unchanged. With coordinates a and d for $\mu$ and $\eta$, and conjugates understood, this gives
$$
 a'=\mu\left(a+\frac{i\bar S}{2\kappa_\mu}\bar a\bar d\right)+O(\rho^3),
 \qquad
 d'=\eta\left(d+\frac{i\bar S}{4\kappa_\eta}\bar a^2\right)+O(\rho^3).
$$
All other outputs are diagonal rotations up to $O(\rho^3)$, where $\rho$ measures the size of the full state error. The factor of two in the first term counts the two distinct input orders.

Remove the linear rotations at step n. Write $e^{i\chi}=i\bar S/|S|$ and use
$$
 A=\frac{|S|}{\sqrt{8\kappa_\mu\kappa_\eta}}\mu^{-n}a,\qquad
 B=\frac{|S|}{2\kappa_\mu}e^{-i\chi}\eta^{-n}d .
$$
These are changes of analysis coordinates. All factors have already been computed from the map. Write C for the other rotating coordinates. Since $\mu^2\eta=1$, direct substitution gives
$$
 A'=A+\bar A\bar B+O(\rho^3),\quad
 B'=B+\bar A^2+O(\rho^3),\quad C'=C+O(\rho^3).
$$
The remainders are uniform in n since all removed phases have unit modulus. The calculation stops at degree two. No convergence of an infinite normal form is required.

## 3. An outward region for the full nonlinear equations

Write $A=L e^{i\theta}$ for $L>0$ and $e^{2i\theta}B=L+\xi$, with complex error $\xi=u_1+i u_2$. This choice tracks phase changes in the resonant pair. Consider $|\xi|,\|C\|\le\delta L$ with any $0<\delta<1/4$. In this region $\rho=O(L)$. Taking the modulus and phase of A after one step gives
$$
 L'=L+L(L+u_1)+O(L^3),\qquad
 \theta'-\theta=-u_2+O(L^2).
$$
In particular, $e^{2i\theta'} B'=(1-2iu_2)(L+\xi+L^2)+O(L^3)$. Consequently
$$
 \xi'=(1-L)u_1+i(1-2L)u_2+2u_2^2-2iu_1u_2+O(L^3).
$$
For small enough L we obtain
$$
 L'\ge L+L^2/2,\quad
 |\xi'|\le(1-L+2\delta L)|\xi|+O(L^3),\quad
 \|C'\|\le\delta L+O(L^3).
$$
The last two right sides are at most $\delta L'$ by shrinking the fixed exit scale. A start with $\xi=C=0$ and any sufficiently small positive L stays in this region until exit. If no exit occurred, each update would increase L by at least half the square of its initial value. This contradicts the finite exit scale. Even the time to first exit is at most of order $1/L_{\rm initial}$ since the reciprocal decreases by at least $1/(2+L)$ each step.

The coordinate changes are uniformly comparable to physical perturbation size in a small neighborhood. The six phase points of the reference orbit are separated. Choose the exit scale small enough that the first exit, including one-step overshoot, stays clear of every other reference phase and all bridges retain positive amplitude. This proves nonlinear Lyapunov instability of the periodic orbit itself. The exit can occur while the recorded winding and signed mean current persist by continuity. No loss of winding or unbounded growth is inferred.

There is a useful consequence for uncertain parameters. For each arbitrarily small initial size take a finite exit with a strict margin over a smaller fixed distance. Continuity of the corresponding finite iterate carries that exit to sufficiently nearby parameter pairs in the simple elliptic region. Thus no common trapping radius for this distance can hold even over a dense subset approaching the resonance. The parameter neighborhood may shrink with the initial size, so the conclusion does not classify any given detuned pair.

## 4. Exact existence of the internal resonance

[The certificate](../mode/resonance_base.py) uses a rational section of parameter space solely to prove that the conditions are simultaneously attainable. This section does not estimate the parameters of the saved History or prescribe any physical value. Put
$$
 x=49/50,\qquad
 \frac{1170429537619}{10^{12}}\le y\le
 \frac{1170429537621}{10^{12}} .
$$
Throughout this interval $b>0$ and $x^3y>1$. The determinant calculation uses a diagonal similarity removing square roots from its off-diagonal blocks. Each of the eleven disjoint t intervals listed by the program has endpoints $(m\pm1)/10^9$ for its displayed integer center m. The even polynomial changes sign on each of the first five intervals and the odd polynomial on each of the last six for the entire y interval. Their degrees exhaust the roots, proving simplicity and the unit spectrum.

Use zero-based indices for these intervals. Let $a=t_9$ in the odd block and $c=t_0$ in the even block. The difference $a^2-2-c$ is positive at the lower y endpoint and negative at the upper, with y derivative less than $-1$ throughout by implicit differentiation. Hence there is a unique root on this section. The implicit function theorem gives a curve through that pair as x varies. Take $\mu=(a+i\sqrt{4-a^2})/2$ and $\eta=\bar\mu^2$. Their traces are a and c.

For any three unit multipliers with product one, their traces $a_1,a_2,a_3$ obey
$$
 a_1^2+a_2^2+a_3^2-a_1a_2a_3-4=0 .
$$
This follows by multiplying out $a_j=z_j+z_j^{-1}$. The certificate excludes zero for every unordered triple with repetitions except $(0,9,9)$. For three equal traces the polynomial factors as $-(a_1-2)^2(a_1+1)$. For the selected triple, opposite signs of the two odd angles would require $\eta=1$. Changing the sign of the even angle alone would require $\eta^2=1$. Both are excluded. This leaves exactly the resonances used above.

Finally, the certificate takes column 0 of the adjugate of the odd pencil and column 3 of that of the even pencil using zero-based indices. The selected diagonal cofactors are bounded away from zero. At the exact resonance these columns are kernel vectors. The Hermitian pencils with the original square roots are used here. On one triple write $d,f$ for their bridge variations and $a',c'$ for the differences of their field variations in the appropriate parity. Write $g=\sqrt{b/3}(3,0,-3)$ and $r=(1,x,1)$. The third derivative on that triple is
$$
 \sum_j\left[
 \frac23 r_j(f_j {a'_j}^2+2d_j a'_j c'_j)
 +\frac23 g_j(d_j^2 c'_j+2f_j d_j a'_j)
 +6y r_j d_j^2 f_j\right].
$$
The full six-cycle gives twice this value since the two odd factors cancel their signs. The pairings also double. Rational interval evaluation, with square roots enclosed by integer squares, proves both pairings positive and the third derivative nonzero. These strict properties continue along a short segment of the resonance curve.

The certificate checks the map-specific hypotheses. The growth argument in §3 establishes exit for the exact nonlinear dynamics. Neither depends on numerical integration or a chosen response law.

