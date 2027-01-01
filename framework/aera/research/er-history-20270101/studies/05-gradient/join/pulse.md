# Can a gradient turn a standing pattern into a circulating one?

**Yes in a specific comparison.** The recovered simultaneous stress rule can select a single interval of unequal contact strengths. If those strengths also weight the wave equation, this interval can produce a lasting signed wave current from a standing initial oscillation with zero initial circulation. The direction follows from the incoming spatial pattern and the ordered edges. A scalar gradient alone does not select a handedness or generate a field from zero.

The source inputs are QMO 66199–66239 and (N.7b–c) for upstream continuity, r19 (32.183–194) for active transfer, and (1.46–53), (2.2–7) for a mode already admitted. This is a four-**site** ring, separate from the paired ring and from four equivalent orientation frames. Equalities between these types of site are unnecessary.

## 1. A temporary change selected by the source threshold

Number the vertices 0, 1, 2, 3 in cyclic order. Compare only adjacent sites. Take alternating orientation vectors $e,f,e,f$ with $p=(1+e\cdot f)/2$ strictly between zero and one. Let $q=1-p$ and require $p\ne q$. All incoming historical signs agree. Every affinity starts at $p$. Take a common positive continuity baseline greater than $d>0$ and add $d(1,-1,0,0)$. Compare a simultaneous incoming step, common coupling $\kappa>0$, $s=\kappa p$, $2s<1$, $\kappa<1$, and the actual threshold ratio $h=S_c/d$. These are inequalities to test, not assigned parameter values. The disturbance can be a common increasing affine reading of energy about equilibrium if the separate storage tests pass.

For a continuity deviation $d(A,-A,-B,B)$ with $A>B\ge0$, let edge affinities be $(p,v,p,v)$ in order $01,12,23,30$. Normalized stresses at sites 0,1 and at 2,3 respectively are
$$
 H(A,B,v)=2p A+v(A-B),\qquad L(A,B,v)=2p B+v(A-B).
$$
The next deviation stays in the same two-coordinate space and is given by
$$
 A'=A-\kappa H(A,B,v),\qquad B'=B-\kappa[2p B-v(A-B)].
$$
Thus $(A_0,B_0)=(1,0)$, $(A_1,B_1)=(1-3s,s)$. Compute $(A_2,B_2)$ using the displayed recurrence at $(A_1,B_1,q)$. Use $H_1,L_1$ evaluated at this incoming middle step and $H_2=H(A_2,B_2,p)$. A sufficient window is
$$
 \boxed{\max(p,L_1,H_2)< h <\min(3p,H_1),\quad A_j>B_j\ge0\quad(j=1,2).}
$$
First only 0 and 1 flip. Their shared affinity stays fixed. The two exterior bonds change from $p$ to $q$. Next those same two sites alone flip back. The support never changes. All strengths return to $p$. At the third evaluation even the largest stress is below threshold. Thereafter uniform-weight averaging commutes with the cyclic difference. Absolute neighbor differences at the next step are bounded by the same nonnegative stochastic average of the present absolute differences. The sum of the two differences at each site has the same bound, so the maximum stress cannot rise. Induction proves no further flips.

**Why this window has interior.** In the limit $p=q=1/2$, fix any $0<s<1/5$. Then $H_1=p(3-10s)$, $L_1=p(1-2s)$, $A_2=1-6s+10s^2$, $B_2=2s-6s^2$, $A_2-B_2=(1-4s)^2$ and $H_2=p(3-20s+36s^2)$. Thus $H_1>p$, $H_1>L_1$ and $H_1-H_2=p s(10-36s)>0$. The inequalities remain strict on an open neighborhood, which includes $p\ne q$ on either side. The midpoint itself gives no contrast. The argument proves existence without tuning a switch time or choosing a numerical parameter.

## 2. What must be true of the ER interpretation

Test LinkAct equal to affinity, the active threshold no larger than $\min(p,q)$, and one common fixed base weight $w>0$. All historical transfers then use active edges. If (32.191) also governs the contacts with zero extra forcing, the required propensity difference on a changed edge is $\Gamma^+(1-p)-\Gamma^-p=q-p$, with the reverse condition on return. On an unchanged edge the difference is zero. This is a constraint on the unknown functions (32.192). The historical sign updates alone do not derive those functions or supply Unit-String admission. A binary activation would be a different model.

Hold vertex labels fixed. Test $W=w\,\mathrm{LinkAct}$ in the unforced wave stencil, using the graph at each incoming update, as in the Science 01 changing-weight comparison. Denote the two realized squared-speed-weighted strengths by $U=c_A^2wp$ and $V=c_A^2wq$. Take $0<U,V<1$, sufficient to put all nonconstant instantaneous modes on the open band by the degree bound. Only one nonuniform update occurs, so the subsequent fixed ring is oscillatory on the selected sector. This is not an arbitrary switching stability argument. The native coefficient, weights and contact permission remain source inputs.

## 3. The conversion is exact

Use the opposite-site sector in [the winding proof](winding.md). The stencil with alternating strengths preserves that sector, even when the two strengths differ. Write $X_n=(H_0[n],H_1[n])$ and $H_2[n]=-H_0[n]$, $H_3[n]=-H_1[n]$. With $\Omega_n=\det(X_n,X_{n+1})$, the one nonuniform update at $n=1$ has the form
$$
 X_2=\begin{pmatrix}2-U-V&U-V\\ U-V&2-U-V\end{pmatrix} X_1-X_0,\qquad
 \boxed{\Omega_1-\Omega_0=(U-V)(a^2-b^2)},\quad X_1=(a,b).
$$
This follows by direct expansion. At all subsequent uniform updates $\Omega_n=\Omega_1$. Start from any pre-existing standing state with $X_0=\ell X_1$ and $a^2\ne b^2$. It has zero $\Omega_0$ and is compatible with the preceding uniform step by running that step backward. No initial net circulation is needed. An exact prediction with the common wave strength eliminated is
$$
 \frac{\Omega_1}{a^2-b^2}=(1-\cos\omega)\frac{2p-1}{p},
$$
where $\omega$ is the independently observed unpulsed phase per update (1.51). The post-event spatial mean loop current is $U\Omega_1/2$ on every uniform update. The signed winding of the polygon of consecutive field samples is $\operatorname{sgn}\Omega_1$. The comparison uses the field itself. No physical angular momentum is inferred from the sign.

### An independent test on both components

There is a stronger test than measuring the determinant alone. Form the two-entry residual $Z=X_2+X_0-2\cos\omega\,X_1$ from the recorded mode. Subtraction of the uniform stencil gives
$$
 Z_0=Z_1=(1-\cos\omega)\frac{2p-1}{p}(a+b).
$$
The two residuals must match with the same sign. The predicted magnitude uses only the incoming orientations and the phase observed outside the change. Test the opposite sites as well. A component of the residual along the original field can escape a determinant-only check. When $a=-b$ the strengths change without disturbing the field. When $a=b\ne0$ they affect the field without producing circulation. This distinguishes a missing input from a genuinely invisible event.

### Controls and accounting

- Disconnect the affinity update and keep the wave strengths equal. The new determinant vanishes for the initial standing wave.
- An initially absent mode stays absent. If $a^2=b^2$, the standing pattern is aligned with a pulse eigenvector and does not convert. Reversing all continuity deviations leaves all stress flags unchanged. Exchanging $a$ and $b$ reverses the circulation in the chosen cyclic convention. The gradient sign by itself is insufficient.
- A strictly downhill positive-conductance current alone cannot circulate around an isolated cycle at steady storage. Here the **wave** persists after the contact change even as the upstream scalar contrast continues to relax. The undamped, fixed-coefficient recurrence is essential.
- The two changes of weights do work. Let $D$ be the unit-weight Laplacian of bonds 12 and 30. The wave operator changes by $(V-U)D$ then its negative. From the [local balance](../forward/modal_current.md), total wave work across both changes is
$$
 \tfrac12(V-U)\left(H[0]^TD H[1]-H[1]^TD H[2]\right)
 =2(V-U)(a+b)^2(\ell-1+V).
$$
Indeed $D^2=2D$ and $H[1]^TDH[1]=2(a+b)^2$. The work can have either sign or vanish. Internal continuity conservation alone cannot compensate an arbitrary net wave-energy change. If these are separate terms in a closed total and no other term changes, nonzero conversion with zero net work requires $\ell=1-V$. Even then temporary storage or compensating exchange is needed at each nonzero-work step. This is a restriction on an incoming phase, not an instruction to set one. A full joint energy law requires measured units and the compensating account.

## 4. Remaining physical question

This solution uses an admitted wave as input. The mechanism selects a change of the distribution of its phases. It does not select a wave from vacuum, a microscopic angle, an absolute energy, a structural winding, the gravitational tensor family, or a clock. The response in [the four-frame calculation](response.md) and this four-site example are separate tests. A common History that supplies them has not been demonstrated. The strongest directly falsifiable comparison here requires an independently recorded pulse, both mode slices, an unpulsed phase, actual transfer permissions and independently accounted graph work.

Run `python3 -I -B check_pulse.py` for the original threshold and wave equations evaluated separately from the reduced formulas.
