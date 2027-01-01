# What the moving bridges fix

The exact scalar result concerns the existing exploratory local-edge equations D2. The angular tests below are conditional. They compare distinct ways one could identify an angular field with the recorded scalar and the measured edge response.

## 1. An exact six-site result with backreaction

Use $j$ modulo six and update index $n$. Write $(DH)_j=H_j-H_{j+1}$ and $\Delta^2 H_n=H_{n+1}-2H_n+H_{n-1}$. The checkpoint equations are

$$
 \Delta^2 H_n=-c_A^2D^T\operatorname{diag}(r_{j,n}^2)DH_n,\qquad
 I_j\Delta^2r_{j,n}=-c_A^2r_{j,n}(DH_n)_j^2
                   -\nu_jr_{j,n}(r_{j,n}^2-r_{j,*}^2).
$$

The [recorded field](input/joint_history.csv) is $H_j(n)=h q_j(n)$ with $h\ne0$ and

$$
 q_j(n)=(-1)^n(3\mathbf 1_{j\equiv n\pmod3}-1).
$$

Its two low edges have $j\equiv n+1\pmod3$ and amplitude $xu$. All four others have amplitude $u>0$, with $0<x<1$. The saved solution fixes $c_A^2u^2=1/3$. Indeed the low gaps vanish and $D^TDq_n=3q_n$, while $q_{n+1}+q_{n-1}=q_n$. Substitution fixes the factor. Assume the saved orbit solves the edge equation for its given parameters. Compare two solutions with those same parameters and the same positive $r$ throughout. Merely prescribing the edge set would not give this condition.

**Claim.** Every real scalar solution sharing these bridge amplitudes has

$$
 H_j(n)=A+Bn+v q_j(n),\qquad v=\pm h .
$$

This holds without any assumed frequency, spatial half-turn symmetry or periodicity of the alternative field. The uniform term has no edge gradient. Requiring periodicity would eliminate its drift $B$.

**Proof.** Subtract the two bridge equations and divide by $c_A^2r_{j,n}>0$. Each squared gap must agree with the saved one. It equals zero on every low edge and $9h^2$ on every high edge. In the field equation all weights can therefore be replaced by the high value without changing its action on the solution. Put

$$
 M=2I_6-D^TD/3,\qquad B_0=[I_6\ 0],\quad B_1=[0\ I_6],\qquad
 B_{n+2}=MB_{n+1}-B_n .
$$

The columns act on the two stacked initial fields. For each $n=0,\ldots,5$ select the two low rows of $DB_n$ in increasing order of $j$ and stack them in time order. The successive ranks are $2,4,6,7,8,9$. Using zero-based indices, rows $(0,1,2,3,4,5,6,8,10)$ and columns $(0,1,2,3,4,6,7,8,9)$ have determinant $128/729$. The two uniform solutions and $q$ give three independent null vectors. Thus they span the kernel. The high-edge gaps force $v^2=h^2$. Conversely the displayed family solves both equations, since a sign reversal leaves the squared gaps unchanged.

Six consecutive interior field observations suffice when their bridge equations are available. For instance, use times 3 through 8 and bridge samples 2 through 9 from the saved record. This shifts the sign of $q$ but leaves the edge pattern unchanged. The two-step field law then fixes the continuation both ways wherever the common bridge data are supplied.

## 2. The linear test is different

At the scalar solution, keeping the bridges unchanged to first order implies $\delta(DH)=0$ on the **high** edges by differentiating the squared gaps. On the low edges the first derivative of a squared zero gap is always zero. Thus one cannot substitute the high weight everywhere in this test.

Write $t=x^2$, let $W_n$ be diagonal with $t$ on low edges and one elsewhere, and define the actual propagation matrices

$$
 M_n=2I_6-D^TW_nD/3,\qquad
 B_{n+2}=M_{n+1}B_{n+1}-B_n
$$

with the same initial blocks as above. Stack the four high rows of $DB_n$ for $n=0,1,2$. The first ten rows with columns $(0,1,2,3,4,6,7,8,9,10)$ have determinant $2(t-3)/3$. It is nonzero on $0<t<1$. The two uniform initial data lie in the kernel, so the scalar variation at fixed bridges is spatially uniform. Perturbations which change the bridges are a different problem.

## 3. What would allow two angular responses?

Work in a **single fixed angular frame** for all sites and updates. The coordinate $\theta$ has period $\pi$. Each angular coefficient is assumed to obey the same real wave equation, with no angular mixing, in this common frame. This is an additional dynamical hypothesis. The r19 half-turn condition alone imposes no such law.

**Pointwise feedback.** Suppose each continuous real angular sample separately obeys the original scalar D2 law with exactly the same bridges. The preceding claim gives $v(\theta)^2=h^2$. Continuity follows for $v$ from any nonzero spatial gap, and the angular circle is connected. Therefore $v$ is constant. No propagating angular harmonic remains. Spatially uniform offsets or drifts may depend on angle but cannot transport an edge gap.

**Averaged feedback.** Instead suppose the bridge force uses the normalized rotation-invariant average of the squared edge gap. This is a *hypothetical extension* of D2. On finite Fourier sums such an average is forced by linearity, invariance under all rotations and preservation of constants. Every nonzero harmonic has zero average, giving integration with $d\theta/\pi$ over one half-turn. Rotation invariance of an arbitrary quadratic form by itself would not force this choice of relative channel strengths.

The low-edge gaps now have zero mean square and so vanish identically for continuous profiles. The rank argument applies componentwise. Disregarding uniform affine terms, restrict the angular profile to the real orders $0,\pm2$. Its general form is

$$
 H_j(n,\theta)=q_j(n)\,[s+\sqrt2\,a\cos(2\theta)+\sqrt2\,b\sin(2\theta)].
$$

The three basis functions have unit norm and are mutually orthogonal in the specified average. Equality of the high-edge force is exactly

$$
 s^2+a^2+b^2=h^2.
$$

At the pure scalar $(h,0,0)$ the two angular directions are independent first variations. They have exactly the same spatial dependence and time evolution. They extend to a finite two-parameter family at fixed bridges with $s=\operatorname{sgn}(h)\sqrt{h^2-a^2-b^2}$ for $a^2+b^2<h^2$. Thus **two angular responses can coexist at fixed bridge intensity under the added law**, provided the scalar component is allowed to adjust. At second order the change of $s$ is $-(a^2+b^2)/(2h)$. Holding the recorded scalar as the angular mean $s=h$ removes both finite variations. Holding a unit-norm linear projection fixed at the full norm has the same consequence by equality in Cauchy–Schwarz.

If only the two real angular components exist, with no scalar component, the same force condition gives a circle $a^2+b^2=h^2$. Its two orthogonal axis states are valid alternatives, but its tangent at a given nonzero state has only one direction. This is a fixed-intensity statement. It does not reduce the usual dimension of an unconstrained linear polarization space.

At first order any field orthogonal to a pure scalar background has zero contribution to its averaged gap force. Such a variation could initially be any solution of the prescribed moving wave recurrence. At second order a low edge with zero unperturbed gap acquires the squared norm of the first-order gap. No correction parallel to the zero background gap can cancel it. Consequently a variation that extends to an exact path at fixed bridges must satisfy the low-gap test of §1. Counting the solutions of the linearized equation alone would overstate the finite freedom.

## 4. Six snapshots determine a common-frame angle sample

Test a different observation hypothesis. Suppose the recorded scalar is the value of the profile at the archived angle $\theta_{j,n}=-(2j+n)\pi/3$. Both the three field coefficients and this angle are expressed relative to the fixed common frame. The coefficient functions now have arbitrary site and time dependence satisfying the actual field recurrence of §2. This test does not require the bridge force equation. Denote the three six-site fields by $s_n,a_n,b_n$ and the observed scalar by

$$
 y_{j,n}=s_{j,n}+\sqrt2\,a_{j,n}\cos(2\theta_{j,n})
                 +\sqrt2\,b_{j,n}\sin(2\theta_{j,n}).
$$

There are 36 free initial coordinates in these three real fields. Six consecutive cuts give 36 samples. For rational matrices, use initial pairs for $a/\sqrt2$, $\sqrt{3/2}\,b$, and $s$ in that order. Let $U_n$ and $V_n$ be diagonal with respective entries $2\cos(2\theta_{j,n})$ and $2\sin(2\theta_{j,n})/\sqrt3$. They take the triples $(2,-1,-1)$ and $(0,1,-1)$ in order of residue $j-n\bmod3$. Stack the six blocks $[U_nB_n\ V_nB_n\ B_n]$, $n=0,\ldots,5$, to form $R$. Exact elimination in the [checker](checks/check_rigidity.py) yields

$$
 \det R=\frac{2^{40}}{3^{22}}(t-4)^7(t-1)^3
 (t^2-7t+8)^2(3t^3-26t^2+72t-65)^2 .
$$

On $0<t<1$ the quadratic decreases to 2 and the cubic increases to $-16$, since its derivative is $9t^2+52(1-t)+20$. Thus $R$ is invertible. The saved $y=hq$ already has the solution $s=hq$, $a=b=0$. It is the only one under this observation rule, even allowing both uniform drift and arbitrary wave frequencies.

A consistent change of coordinates for both field and detector leaves the measurement unchanged if all propagation matrices are transformed with it. A rule where the **physical profile follows the rotating detector** and propagation is postulated in that moving basis is a separate dynamical hypothesis. The displayed determinant is for the fixed common-frame recurrence. Other even harmonics can also alias on this sample and lie outside the three-field test.

## 5. Source boundary and continuation

- MK-ULTRA revision b64366b63976aba49dfb657ad3d87b3bd4ddfe14, api/gr-qmo/checkpoints/expanded/MKUltra_ER_TimeShell_Integration_v0_1/REPORT.md, lines 236–265 and 329–341. These give D1–D2, the status of backreaction and the need for a tensor map.
- api/gr-qmo/api/GR_QMO_API_FULL_CURRENT/GR_QMO_API_CURRENT_CANONICAL.md, lines 63307–63319 and 63962–63982. The local-edge branch is exploratory. The half-turn angular condition permits multiple even orders.
- Frozen r19 in framework/aera/r19/edition/chapters/, 0001-Graviton.md lines 274–296, 1280–1332, 3304–3344 and 4811–4825, and 0002-Gravity.md lines 39–77. Equations (1.278)–(1.280) require a continuity-tensor generator and compatible evolution. A scalar mode or two angular amplitudes alone leave these requirements unresolved.

Equality of bridge histories is necessary for the specified same-bridge problem. It does not identify all occurrence records, all orientation data or the Time Shell metric. The record must independently specify the local angular space, which observation is preserved, how angular forces feed the bridges and which tensor map reads both responses. None of the conditional angular rules above is being adopted as an existing native law.
