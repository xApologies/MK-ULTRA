# Can the existing Time Shell supply the quantum normalization?

This calculation works on the fixed-graph comparison. It uses r19 (2.2–12), the [ER–Time Shell report, §§2–4](https://github.com/xApologies/MK-ULTRA/blob/88a3566c9f04596565ab9fd0be7beb76b8c2c138/api/gr-qmo/checkpoints/expanded/MKUltra_ER_TimeShell_Integration_v0_1/REPORT.md#L32-L168) and the [earlier two-channel quantum branch](https://github.com/xApologies/MK-ULTRA/blob/88a3566c9f04596565ab9fd0be7beb76b8c2c138/framework/aera/research/er-history-20270101/studies/origins/01_New_results/C_Quantum/quantum_branch.md). It connects the spectral shape, the symplectic normalization and the stress impulse in the same clock. The physical coupling is a hypothesis to test.

## 1. One normal mode and one clock

Put $D=c_A^2 L_{\rm ER}$ and restrict to stable, nonendpoint eigenvalues $0<z<4$. Write $\theta=2\arcsin(\sqrt z/2)$. The QMO recurrence is $q_{n+1}-2\cos\theta\,q_n+q_{n-1}=0$. Matching an independently measured physical frequency $\omega$ in an unaliased interval requires $\theta=\omega\tau$ for the same physical step $\tau$ in both polarizations. Matching this equation alone leaves the amplitude undetermined.

Use the canonical action N2 in its unit-mass coordinates. In physical action units denote the kinetic pairing on the normalized mode by $m$. This notation **records the actual pairing** of a proposed realization. N2 does not calibrate it in physical units. It is neither a new coefficient of the dynamics nor a quantity to adjust. Equivalently absorb the actual pairing into the coordinates and use $m=1$ in those coordinates. For one mode set $p_n=m(q_{n+1}-q_{n-1})/2$. This is the centered canonical momentum, a shear of the one-step momentum by a term proportional to $q_n$. The map is

$$
\binom{q_{n+1}}{p_{n+1}}=
\begin{pmatrix}\cos\theta&1/m\\-m\sin^2\theta&\cos\theta\end{pmatrix}
\binom{q_n}{p_n}.
$$

The N3 invariant with the pairing restored is $I=p_n^2/(2m)+m\sin^2\theta\,q_n^2/2$. On the principal positive harmonic branch the exact continuous-time generator sampled at $\tau$ is $H_{\rm log}=(\theta/\sin\theta)I/\tau$. Integrate Hamilton's equations to verify the matrix. A single constant conversion of N3 to physical generator energy fails at two distinct positive phases because $\theta/\sin\theta$ is strictly increasing. This does not rule out a spectrally dependent energy map. The QMO does not declare N3 to be calibrated physical energy.

Let $P_z$ be the orthogonal projector on an eigenspace in the mass-normalized graph. Let $R$ be the actual instantaneous two-component metric readout on this graph and let $B_z=R P_z R^T$ in mass-normalized coordinates. In the original common-$m$ coordinates use $B_z=R P_z R^T/m$. In general the mass-normalized readout is the original one composed with the inverse square root of the kinetic pairing. If stress is coupled as $-h:T/2$, its action on the canonical momentum is fixed by the transpose of the **same** readout. Using the vacuum of the specified positive oscillator and the canonical commutator, this line contributes

$$
W_z(n)=\frac{\hbar B_z}{2\sin\theta}e^{-in\theta},\qquad
R_z^{\rm ret}(n)=\frac{B_z}{2\sin\theta}\sin(n\theta),\quad n>0.
$$

The second object is the response to a unit **time-integrated stress impulse** at cut zero. It differs from the response to continuous matter waves in the [paired test](joint_test.md). Both equations follow from the same one-step commutator. A finite physical system can also reproduce the same two-point data if its physical transition vectors have these Gram matrices. Exact canonical commutators throughout a finite Hilbert space are unnecessary for that narrower claim.

Comparison with the two Study 33 targets yields the same condition twice,

$$
\boxed{ B_z=32\pi G_N\,\tau\,\frac{\sin\theta}{\theta}I_2. }
$$

An exact single line in the full output also requires no other visible weights in that projected mode, including no unaccounted zero-gap block. The right side is a prediction in physical units, never a definition of $R$. One coordinate, or two linearly dependent coordinates, cannot supply this rank. If a fixed normalization gives the same $B_z$ at multiple distinct frequencies, it fails exact matching at all but one. This is a finite-step effect. Its relative size begins at $\theta^2/6$ in the long-wave expansion.

### Independent check from the represented action

For a normalized strain component in the Einstein branch the reduced mass is $m_g=1/(32\pi G_N)$. Solve its harmonic equation on one interval with endpoints $a,b$. Substitution into the action, or integration of $d(h\dot h)/dt$, gives the exact endpoint action
$$
S_{\rm end}(a,b)=\frac{m_g\omega}{2\sin\theta}
\big[(a^2+b^2)\cos\theta-2ab\big].
$$
Its mixed derivative has magnitude $m_g\omega/\sin\theta$. Its reciprocal is the required $B_z$. The time-step factor thus comes from a boundary-value calculation independent of the Fourier-series argument. Importing this action into the native theory would assume what is to be established. A finite-interval classical action also does not specify a quantum state.

## 2. An explicit native quantity to calculate

The retained-interior formula T4 gives the shell stiffness
$$
D_s(z)=D_{ss}-zI-D_{si}(D_{ii}-zI)^{-1}D_{is}.
$$
Away from interior poles set
$$
N(z)=-D_s'(z)=I+D_{si}(D_{ii}-zI)^{-2}D_{is}.
$$
Let $Q$ have columns spanning the null space of $D_s(z)$ at the physical eigenvalue. Lifting these shell columns back into the interior gives $V=\begin{pmatrix}Q\\-(D_{ii}-zI)^{-1}D_{is}Q\end{pmatrix}$ in block-column notation. Its Gram matrix is $Q^T N(z)Q$. Hence the shell block of the orthogonal spectral projector of the *whole* graph is
$$
\boxed{ P_z^{ss}=Q[Q^T N(z)Q]^{-1}Q^T .}
$$
This follows by using the orthogonal projector $V(V^TV)^{-1}V^T$. Its sign convention is the coefficient of $(z-\zeta)^{-1}$ in the resolvent $(D-\zeta I)^{-1}$. With actual shell-only mass-normalized readout $R_s$, calculate $B_z=R_sP_z^{ss}R_s^T$. Interior readout or an independent direct source requires the full lift. At an interior pole use the full spectral projector instead of the singular inverse. The formula uses the dynamic derivative at the mode. Replacing it with the static $N(0)$ loses the frequency dependence.

This identifies a precise way for the unresolved ER environment to affect both response and fluctuations. Its effect is constrained by the same graph and kinetic geometry as the mode.

## 3. A restricted obstruction across three distinct frequencies

Test the natural special case in which the shell block has two coordinates, both null at each candidate line, the readout and physical clock are fixed, and the interior $D_{ii},D_{is}$ are independent of the compared spatial mode. Only the shell block $D_{ss}$ may vary with spatial momentum. Assume full rank, $0<z$ below the first coupled interior pole, and interior eigenvalues at most 4 as follows from the stable global bound. The same argument applies to a larger system restricted to an identical two-dimensional shell null space across the comparisons. In that case restrict $N$ to this fixed orthonormal pair.

The required law becomes $N(z)=f(z)R_s^TR_s/(32\pi G_N\tau)$ on that pair, where
$$
f(z)=\frac{\theta}{\sin\theta}=\int_0^1\frac{du}{1-zu(1-u)}.
$$
To check the integral put $u=(1+v)/2$ and integrate the resulting reciprocal quadratic. On any fixed unit shell direction $v$, the actual function is
$$
n(z)=v^TN(z)v=1+\sum_j\frac{w_j}{(a_j-z)^2},\qquad w_j=\|P_jD_{is}v\|^2\ge0 ,
$$
where $a_j$ and $P_j$ are the interior eigenvalues and projectors. There are no free weights here. For a coupled direction, differentiation gives
$$
\frac{n''}{n'}\ge\frac{3}{4-z},\qquad
\frac{f''}{f'}\le\frac{2}{4-z}.
$$
The first ratio is a weighted mean of $3/(a_j-z)$ with positive weights. The second is a weighted mean of $2u(1-u)/(1-zu(1-u))$ and uses $u(1-u)\le1/4$. Thus $n$ is strictly convex as a function of $f$. It cannot meet a straight line proportional to $f$ at three distinct frequencies. A decoupled direction is constant and cannot even match two. The result applies only below the first coupled pole with fixed interior, fixed readout, fixed clock and a common shell plane. It excludes that particular explanation for the exact broadband shape. It does not exclude momentum-dependent internal geometry, memory in the readout, different active subspaces, other sectors, or an effective low-frequency limit.

This comparison is most naturally applied to momentum blocks or sectors with the uniform mode removed. In an ordinary connected Laplacian with a two-coordinate shell, both shell coordinates cannot be null at a positive $z$ below the first interior pole. Along the shell trace of the constant zero mode the Schur form starts at zero and is strictly decreasing there. A double null would make that form vanish again. When making the larger-space restriction, assume the displayed plane is the entire visible null space with the stated projection, or that other null vectors decouple in the lifted Gram inner product as well as in the readout.

## 4. Status

The same unseen degrees of freedom enter both amplitudes through $N(z)$ on this branch. Their contribution can now be tested without a fitted residue. The supplied six-site orbit is time-dependent and is not substituted into this fixed-graph theorem. Its separate test is in [the return analysis](orbit.md).
