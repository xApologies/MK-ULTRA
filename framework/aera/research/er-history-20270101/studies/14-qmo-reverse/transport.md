# From the inherited classes to a moving wave

This calculation tests the prior sign-reversing six-site solution of the exploratory local-edge equations D2. The source equations are in the MK-ULTRA ER–Time Shell checkpoint §7.1, lines 236–265. The maintained QMO explicitly distinguishes this branch from activated original physics at 63307–63319. The inverse below is conditional on the previously recovered three-way distinction. It does not derive its initialization. There are no newly assigned physical scales.

## 1. A two-component readout from the actual counts

At step n put s = j − n modulo three for the site residue. In the earlier cyclic construction a strand with starting offset k carries r = k + n modulo three. Read the [36 trajectories](input/strand_history.csv) with the same naming as the preceding D4 study. For one representative of each opposite-site pair, count the occupants of each class. Rows below are s, columns are r, both in order 0, 1, 2.

$$
 N=\begin{pmatrix}2&2&1\\3&2&3\\1&2&2\end{pmatrix},\qquad
 N_{sr}=2+\mathbf1_{s=1}-\mathbf1_{r=2-s\pmod3}.
$$

All seven [routing rules](input/decisions.csv) have the same matrix at each step in these coordinates. In fixed site coordinates the matrix is $P^nN$ where $P(a,b,c)=(c,a,b)$. Applying N to any three class coefficients whose sum is zero just reverses their order and changes sign. Thus it preserves their Euclidean inner product exactly on that plane. Using all six site entries duplicates the norm squared, so an isometric lift to six entries would divide by $\sqrt2$. Field values below use the original repeated-site convention.

Let $e=(2,-1,-1)^T$, $f=(0,1,-1)^T$. Since $N(1,1,-2)^T=e$ and $N(1,-1,0)^T=f$, the earlier signed field on the reduced triple is
$$
 H_n/h=(-1)^nP^nN(1,1,-2)^T .
$$
The coefficients are the unique inverse on the zero-sum plane for the given reference field. They do not set a new interaction. For $\zeta=e^{2\pi i/3}$, the full phase also follows,
$$
 Z_j(n)=-\zeta(-1)^n\sum_{r=0}^2 N_{sr}\zeta^r
       =\exp[-i(2j+n)\pi/3].
$$
The sign requires update parity, since the inventory repeats after three updates. The reference ordering and phase origin are those of the saved solution. A different specification co-advecting the class coefficients has $P^nNP^n c=Nc$ for all zero-sum c. It cancels the spatial motion. The native comparison needs an independently justified fixed orientation, parity and readout.

The [class check](checks/check_class.py) verifies the identities at all 108 site readings for each route. This is an inverse identity on a previously constructed dataset. Neither the existence of the readout nor the three-point Fourier transform proves physical spin. In particular, sampled rotations do not fix the continuous rotation generator.

## 2. Only one of the two directions propagates at the saved frequency

Let x be the low to high ratio of positive bridge amplitudes. The saved sign-reversing orbit has $0<x<1$ and the squared speed times the high weight equals $1/3$, forced by the wave equation. With $D=I-P^T$ and the opposite-site reduction, the instantaneous wave operator is
$$
 L_n=P^nL_0P^{-n},\qquad L_0=D^T\operatorname{diag}(1,x^2,1)D/3.
$$
Directly $L_0e=e$ and $L_0f=df$ with $d=(1+2x^2)/3<1$. For either vector $u=e,f$ the candidate $q_n=(-P)^nu$ satisfies $q_{n+1}+q_{n-1}=q_n$. The D2 wave equation additionally requires $L_n q_n=q_n$. It holds for e. For f the residual is $(d-1)q_n$. The relative discrepancy is $2(1-x^2)/3$. Setting x to one erases the modulation and is outside this branch.

In fact, every solution on this plane with that exact temporal law for the same prescribed bridges must satisfy $q_n=a_n(-P)^n e$. The two adjacent rotated vectors are linearly independent, so substituting in the law gives $a_{n+1}=a_n=a_{n-1}$. Thus there is one real direction of such solutions. The two real entries of a recorded waveform are insufficient to establish two independent radiative inputs.

## 3. A stronger restriction with prescribed moving weights

Consider any finite input space and a family of linear maps to the two-dimensional plane such that every column solves the unforced recursion for these weights at every step. Can both output rows be orthonormal at every step? This includes compression of a unitary evolution by an onto coisometric readout at each step. It allows time-dependent readout maps, as long as the resulting columns obey the same wave equation.

Use the orthonormal basis $e/\sqrt6,f/\sqrt2$ and rotate back by $(-P)^n$. Call the resulting column $v_n$. Then
$$
 Mv_{n+1}+(\operatorname{diag}(1,d)-2I)v_n+M^Tv_{n-1}=0,\qquad
 M=\tfrac12\begin{pmatrix}1&\sqrt3\\-\sqrt3&1\end{pmatrix}.
$$
The matrix on substituting $v_n=z^n v$ has determinant $(t-2)(d+2t+1)/2$ with $t=z+z^{-1}$. At $z=1$ the eigenspace is the first axis. Its generalized, linearly growing solution cannot enter a bounded column. At the remaining conjugate roots, $t=-(1+d)/2$, the first row gives
$$
 \frac{|v_1|^2}{|v_2|^2}=\frac{3(4-t^2)}{(2-t)^2}
 =\frac{3(3-d)}{5+d}=1+\frac{4(1-d)}{5+d}>1.
$$
For every bounded column, the arithmetic long-time mean of the squared first component is at least this ratio times that of the second. Cross terms vanish by the geometric-sum identity for distinct unit phases, and the constant term only adds to the first. Summing over the finite input basis contradicts both rows having squared norm one at every step. Thus the prescribed moving scalar graph cannot give this particular norm-preserving full-plane representation. The same result holds for **nine consecutive snapshots** with this recurrence at their interior times. Extend the linear recurrence mathematically from the first two slices. Each entry in the rotating frame lies in the span of $1,n,z^n,z^{-n}$ for the two nonconstant roots. Each squared row norm minus one therefore solves a homogeneous scalar recurrence with characteristic polynomial
$$
 (X-1)^3(X-z)^2(X-z^{-1})^2(X-z^2)(X-z^{-2}).
$$
Nine consecutive zeros force all later values to vanish. The extended columns would remain bounded and the same mean-square contradiction follows. This is a finite obstruction on the specified snapshots. It does not require the actual nonlinear system to remain stable indefinitely. It leaves open extra measured components, a different norm, a memory-dependent response and the full native theory.

## 4. Allow the bridges to respond

A prescribed background omits the response of the edge amplitudes. The following result is for the linearization of D2 itself at fixed parameters on the homogeneous sign-reversing branch. It tests the **pure carrier frequency** in the observed, opposite-site-even, mean-free field. Other frequencies, extra observables and mixed-frequency responses are outside the conclusion.

For reference, the local equations are
$$
 \Delta^2 H=-c_A^2D^T\operatorname{diag}(r_e^2)DH,\quad
 I\Delta^2 r_e=-c_A^2 r_e(DH)_e^2-\nu r_e(r_e^2-r_*^2).
$$
Here r with an edge index denotes a bridge amplitude, distinct from the class r. The orbit has $H_n=h(-P)^ne$ and bridge triple $uP^n(1,x,1)^T$. Substitution gives
$$
 c_A^2u^2=1/3,\quad y=\nu u^2/I,\quad r_*^2/u^2=x^2+2(1-x)/(xy),\quad
 b=9c_A^2h^2/I=(1-x)[1+2/x-y(1+x)]>0 .
$$
These are inherited orbit constraints. Perturb the field by $(-P)^n v_n$ and the bridges by $P^n w_n/\sqrt I$. The half-turn sectors decouple, and the uniform field has zero gradient. Linearizing gives the edge equation
$$
 Pw_{n+1}+P^T w_{n-1}+\operatorname{diag}(A-2,C-2,A-2)w_n+J^T v_n=0
$$
where $A=1-x+2y$, $C=2yx^2-2(1-x)/x$, $g=2\sqrt{b/3}$ and $J=gD^T\operatorname{diag}(1,0,-1)$. The mixed term comes from differentiating the two nonzero signed edge gaps.

Require the observed perturbation to obey $\delta H_{n+1}+\delta H_{n-1}=\delta H_n$. Then $\delta H_{n+3}=-\delta H_n$ and $v_n=\alpha_n e+\beta_n f$ has period three. The field equation now reads $Jw_n=(I-L_0)v_n$. Thus $w_n=(-m\beta_n,\ell_n,m\beta_n)^T$ where $m=(1-d)/g>0$. The first edge equation fixes $\ell_{n-1}$ from periodic data, so the edge perturbation in the moving frame also has period three. Work with the three Fourier components.

**Constant component.** Put $R=g/m=2(1+2/x-y(1+x))/(1+x)$. The outer edge equations give $\ell=-3g\alpha$ and $(3-A-R)\beta=0$. But $3-A-R=(x-1)(x+2)^2/[x(x+1)]<0$. Hence $\beta=0$. The remaining equation is $(C-2)\ell=0$ with $C-2=2(x^3y-1)/x$. Only $x^3 y=1$ permits a nonzero direction, and then there is just one real direction. At this boundary the earlier linear stability analysis finds a generalized growing mode. The equality is not a recommended parameter choice.

**Nonconstant component.** Let $z$ be a nontrivial cube root of unity and $\Delta=z-z^2$. The required temporal law gives $Pv=zv$. Normalize its nonzero f component to one, so $v=\Delta e/3+f$. The outer rows sum to $\ell=(m+2g)\Delta$. The remaining conditions are
$$
 3-A+2R=0,\qquad (C-2)(1+2R)-1=0 .
$$
The first gives $y=(x+2)(x^2+x+4)/(6x(x+1))$. With that substitution the left side of the second becomes
$$
 \frac{(1-x)(x+2)}{9x^2(1+x)^2}
 (2x^6+7x^5+15x^4+16x^3-7x^2-45x-24).
$$
On $0<x<1$ the positive terms in parentheses sum to at most $40x^3<45x$. The expression is strictly negative. The conjugate component has the same obstruction. If the field component vanishes, the first edge equation also eliminates the remaining middle coordinate.

**Consequence.** With feedback there is no pair of independent field perturbations at this exact pure temporal frequency. Away from the exceptional equality there is no nonzero field perturbation of this kind at all. The background itself is a finite-amplitude solution. Scaling it need not preserve the coupled equations, so this result does not contradict the background. See [symbolic checks](checks/check_moving.py). No conclusion about general nonlinear stability, other sectors or the frequency of a physical graviton is drawn.
