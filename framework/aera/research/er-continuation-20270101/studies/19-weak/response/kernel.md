# The delayed field response separates bridge memory from direct propagation

## 1. Source and result

The original r19 Gravity equations (2.8–10) retain two cuts when eliminating an interior. The two off-diagonal blocks couple the observed and hidden variables. A changing graph requires ordered products. Here the hidden variables are the perturbations of the six real bridge amplitudes in the exploratory D2 system. The measured variables are the six modal field perturbations. This is an application of the elimination argument, not a claim that the bridge amplitudes are literally the r19 interior nodes or that the measured field has been identified with a physical Time Shell.

**On the fixed-sign branch, the memory that crosses a weak cut changes sign precisely at the instability threshold.** Its derivative vanishes at the threshold. The field itself need not vanish there. A test using a single spatial pattern can distinguish the direct field propagation, the one-step memory and the two-step memory. The latter two also distinguish time-dependent signs that the undisturbed field cannot read.

## 2. Differentiate the full coupled evolution

Write $F=H/h,\ R=r/u$, $c_A^2u^2=1/3$, $D_jF=F_j-F_{j+1}$ on a six-cycle. Use the recorded wave $F_n=(-P)^n(2,-1,-1,2,-1,-1)^T$ with P advancing one site. Let $x$ be the weak-to-strong amplitude magnitude ratio, $y=\nu u^2/I$, $\beta=r_*^2/u^2$, $A=2+y\beta$, $b=9c_A^2h^2/I$ and $s=x^3y$. Here I is bridge inertia, and $\mathrm{Id}$ denotes the identity. The unforced dimensionless recurrence is
$$
 F_{n+1}+F_{n-1}=\left(2\mathrm{Id}-D^T\operatorname{diag}(R_n^2)D/3\right)F_n,\quad
 R_{n+1}+R_{n-1}=(A-yR_n^2-b(DF_n)^2/9)R_n .
$$
Last-line edge operations are componentwise. The two possible signed patterns are derived in [signed.md](signed.md). The original branch is constant in sign on each edge. The other pattern must be distinguished before applying its stability result.

Use $f=\delta H/h$ and $w=\sqrt I\,\delta r/h$, so $\delta R=z w/2$ with $z=2\sqrt{b/3}$. Set
$$
 B_n=2\mathrm{Id}-D^T\operatorname{diag}(R_n^2)D/3,\qquad
 T_n=\operatorname{diag}(R_n DF_n/3)D ,
$$
$$
 M_n=\operatorname{diag}\left(A-3yR_n^2-b(DF_n)^2/9\right).
$$
The exact first variations are
$$
 f_{n+1}+f_{n-1}=B_nf_n-zT_n^T w_n,\qquad
 w_{n+1}+w_{n-1}=M_n w_n-zT_n f_n .
$$
The same mixed coefficient in both equations follows from the D1 action in inertia-normalized variables. It is not fitted. At strong times the corresponding diagonal entry of $M_n$ is $A-3y-b$. At a weak time it is $c=A-3yx^2$. On the original positive branch $A x=2+s$, so
$$
 \boxed{c=2(1-s)/x.}
$$
This derivative is the response of the next amplitude to a change of the present one at fixed old amplitude and field. In contrast, the direct field coupling on that very edge is zero when $D_j F_n=0$.

## 3. The retarded operator and the observable sign

Let $G_{k,k}=0,\ G_{k+1,k}=\mathrm{Id}$ and $G_{n+1,k}=M_nG_{n,k}-G_{n-1,k}$ for $n>k$. Let $w^{(0)}$ solve the homogeneous bridge variation with the actual starting cuts at $l-1,l$. For $n\ge l$ direct induction gives
$$
 w_n=w_n^{(0)}-z\sum_{k=l}^{n-1} G_{n,k}T_k f_k ,
$$
$$
 f_{n+1}-B_n f_n+f_{n-1}
 =-zT_n^T w_n^{(0)}+\sum_{k=l}^{n-1}\mathcal K_{n,k}f_k,\qquad
 \mathcal K_{n,k}=z^2 T_n^T G_{n,k}T_k.
$$
One may not discard the first term when the hidden initial cuts differ. The delay indices refer to the **force** at n. Its effect is read in the field at $n+1$.

Write $d_j=e_j-e_{j+1}$ and $L_j=d_jd_j^T+d_{j+3}d_{j+3}^T$ with cyclic site indices. Each $L_j$ has trace four. In the notation of [the sign classification](signed.md), $\tau$ compares consecutive strong amplitudes, and $\lambda$ compares the strong amplitudes separated by a weak time. The gap pattern at cuts $-1,0,1$ is $(0,3,-3),(3,0,-3),(3,-3,0)$ twice. Consecutive nonzero gaps agree in sign at their shared edge. A pair straddling the weak time has opposite signs. Therefore
$$
 \mathcal K_{1,0}=\tau z^2 L_0,\qquad
 \mathcal K_{1,-1}=-\lambda z^2 c L_1 .
$$
The same formulas hold after shifting the labels and the phase together. On the original branch $\tau=\lambda=1$,
$$
 \boxed{\frac{\operatorname{tr}\mathcal K_{1,-1}}{\operatorname{tr}\mathcal K_{1,0}}
      =-c=\frac{2(s-1)}{x}.}
$$
It is negative for $s<1$, zero at the unstable equality, and positive on the side still eligible for stability. This equals the limiting signed precursor ratio of the [independent backward calculation](../native/activation.md). The agreement is exact in the linear response limit. A single finite reduction requires its nonlinear expression.

## 4. How to read the two contributions with one direction

Use $v=(0,1,-1,0,1,-1)^T$. It lies in the mean-free, half-turn-even crossing plane and is proportional to the recorded difference $F_{-1}-F_1$. It carries no fitted direction. Compare the derivative of a family of states with $f_{-2}=0,\ f_{-1}=v,\ w_{-2}=w_{-1}=0$. Equivalently compare a modal impulse at $-2$ on the common prior pair, keeping bridge inputs unchanged. This is an independent response probe in the sense of r19 (2.3). The native source law has zero drive. If neither the initial variation nor an independently warranted test response exists, the following data have not been supplied.

The first field response is $f_0=B_{-1}v$, giving $x^2=1+3(f_0)_0$. Form two residuals using the **reference** $B_n$ and site index 2, counting from zero:
$$
 Z=(f_1-B_0 f_0+v)_2,\qquad Y=(f_2-B_1 f_1+f_0)_2.
$$
Since $(L_2 v)_2=-1$, $Z=-\tau z^2$. In Y the contribution from $\mathcal K_{1,0} f_0$ has support on edges 0 and 3 and vanishes at site 2. Since $(L_1 v)_2=-2$, one obtains
$$
 Y=2\lambda z^2 c,\qquad b=3|Z|/4.
$$
Thus on the positive branch, for the signed residuals **in this site convention**,
$$
 \boxed{Z<0,\qquad s=1+\frac{xY}{4Z}.}
$$
In particular $Y>0$ indicates the unstable side, $Y=0$ the unstable threshold and $Y<0$ the side needing more tests. The sign convention of Y is the reverse of the trace ratio. Independently evaluate $y=[1+2/x-b/(1-x)]/(1+x)$ and require $x^3 y$ to match. If $Z>0$, use the [other branches](signed.md). If $Z=0$, the specified nonzero reference wave and probe cannot account for the data. A finite-amplitude alternative with a fully specified normalization is given in [reflection.md](reflection.md).

## 5. A restriction on interpreting the delay

On a literal partition of the nodes of the **linear scalar nonnegative** adjacency recurrence, the off-diagonal shell-to-interior and interior-to-shell blocks of $2\mathrm{Id}-c_A^2L$ have nonnegative entries. The first lag of the eliminated kernel is their product, also for two prescribed consecutive graphs if the partition and frame are fixed. It has only nonnegative entries. The nonzero matrix $\tau z^2 L_0$ has both signs, for either value of $\tau$. Thus these kernels cannot agree as full matrices on all labeled shell inputs. This is an obstruction to that literal scalar interpretation. It does not exclude projected inputs, signed frames, edge contrasts, a state-dependent graph derivative or a restricted readout.

[Exact normalized differentiation, memory products and response check](check_kernel.py)
