# When can a contact change convert a standing wave without net work?

**Result.** The six-site comparison admits a pulse for which the graph changes the direction of wave transport but contributes exactly zero discrete work on each switched edge at each change. The required strengths and incoming field are testable. Neither is guaranteed by the historical update. Even in this case, a single such pulse cannot convert the entire standing oscillation to a one-way harmonic.

## 1. Account separately for each switch

Use frozen r19 (1.46–53), (2.3–7), (2.269–271), (32.50), (32.183–196), (32.223–224), (N.7b–c) and GR QMO canonical lines 53635–53683, 66199–66239. We use the **unnormalized** symmetric Laplacian and the same fixed site labels at every depth. A changing sequence of weights is the Science 01 extension in `run/foam/results.md`, lines 13–25. Zero modal drive is essential here. Physical energy, native History Energy, SiteCont and StepInv have distinct types.

Write $K=c_A^2W$ for the symmetric wave coefficients and $L_n$ for their Laplacian. For $H_{n+1}=2H_n-H_{n-1}-L_n H_n$, the fixed-graph expression from (2.7) evaluated at each outgoing slice gives

$$
 E_n=\tfrac12\|H_{n+1}-H_n\|^2+\tfrac12 H_n^T L_n H_{n+1},\qquad
 E_n-E_{n-1}=\sum_e W_{e,n},\qquad
 W_{e,n}=\tfrac12(K_e^n-K_e^{n-1})(D_eH_{n-1})(D_eH_n).
$$

Here $D_e$ denotes the endpoint difference on one undirected edge. $W_{e,n}$ with both subscripts denotes **work**, separate from the wave weight $W$. Subtract the two expressions for $E$, adding and subtracting the previous cross term evaluated at $L_n$. The recurrence cancels the kinetic difference, leaving the displayed bilinear term. The same work holds for any allocation with the same global StepInv. In the symmetric local accounting from the preceding energy-gradient supplement, each endpoint receives half of each incident work and the modal flux is $K_{ij}(H_i-H_j)(v_i+v_j)/2$ with $v=(H_{n+1}-H_{n-1})/2$.

The closed simultaneous historical transfer conserves its total continuity. If a separate amount proportional to this total and the wave are both counted in a closed energy, their physical calibration is needed to add them. However, with constant positive conversion factors and no other contribution, conservation at each update requires **zero sum of graph work at each update**. If the sum is nonzero, another sector must supply the negative of the measured work in common units. A zero sum over both changes together permits temporary borrowing. Vanishing work on each changed edge separately is stronger than vanishing total work. It avoids relying on cancellation between distant links.

## 2. Exact energy test on the six-site ring

Take two copies of the three-site pattern around one six-cycle, $H_n=(a_n,b_n,-a_n-b_n)$ repeated in that order. Weights on successive bonds are all $U$ before and after, and $(U,V,V)$ repeated at update 1 only, $U\ne V$. Take $0<U,V<1$. The maximum degree is less than 2, so all nonconstant modes of each connected snapshot lie in the open oscillatory band by the Laplacian quadratic form. The recurrence after the pulse is fixed. Use an incoming standing wave $H_0=\ell H_1$ with $a=a_1$, $b=b_1$ and $a^2\ne b^2$. The reference $H_0=0$ below means zero displacement on that slice. The next slice must already carry a nonzero oscillation.

Set $D_n=(a_n-b_n)/2$, $S_n=3(a_n+b_n)/2$, $D=D_1$, $S=S_1$. The three entries are $D_n+S_n/3,-D_n+S_n/3,-2S_n/3$. The two switched edge differences per triple are $S_n-D_n$ and $-S_n-D_n$. Direct substitution gives

$$
 D_2=(2-2U-V)D-D_0,\qquad S_2=(2-3V)S-S_0.
$$

The two total works in time order are

$$
 2(V-U)\ell(D^2+S^2),\qquad
 -2(V-U)(D D_2+S S_2).
$$

Consequently zero total work at **each** change is equivalent to
$$
 \boxed{\ell=0,\qquad (2-2U-V)D^2+(2-3V)S^2=0.}
$$
For nonzero conversion $DS\ne0$, the two factors in parentheses must have opposite signs. This allows a continuum of weight pairs. Zero work **on each changed edge separately** further requires
$$
 (S-D)(S_2-D_2)=(S+D)(S_2+D_2)=0.
$$
If $S\ne\pm D$, both output coordinates would vanish, forcing $U=V$. Otherwise substitution gives the complete criterion
$$
 \boxed{\ell=0,\quad a=-2b\ \text{or}\ b=-2a,\quad U+2V=2.}
$$
The amplitude must be nonzero. At $a=-2b$ the three successive fields, repeated around the ring, are
$$
 (0,0,0),\quad b(-2,1,1),\quad (U-V)b(1,-2,1).
$$
At the first change the old field differences vanish. At the return, on each changed bond either its middle difference or its final difference vanishes. There is no unaccounted work from the two changes in this discrete invariant. The energy can still move between sites. The opposite handedness follows by exchanging the first two entries.

**No inference of a free physical switch.** Varying the coefficient of one edge in the fixed-field action (2.5) gives $-(D_eH_n)^2/2$. It can be nonzero even when $W_{e,n}=0$. The calculation removes a particular energy obstruction. It supplies neither a graph action, stress tensor nor a rule for free variation of the incidence strengths. Compensation, if present, needs its own admission and units. The paired exchange of (32.223–224) describes a covariant balance and does not evaluate this discrete exchange. A fixed conservative transfer cannot cancel wave work for every independent incoming wave amplitude, since work scales as the square of the wave amplitude while that transfer is held fixed.

## 3. A prediction using the step phase alone

Write $\delta=U-V$. In the restored graph $\cos\omega=1-3U/2$ on the repeated three-site harmonic of the six-cycle, $k=2\pi/3$. The determinant $\Omega=a_n b_{n+1}-b_n a_{n+1}$ has gained $(U-V)(a^2-b^2)$ and is conserved thereafter. For a closed loop with this common phase, summing the symmetric flux cancels diagonal products. Each adjacent pair has the same determinant, so the **spatial** mean signed current per edge is $\bar J=U\Omega/2$ after the change. Use the mean energy per site $\bar E=E/6$. For $a=-2b$ in the edgewise branch we have $\bar E=b^2$, $\Omega=3\delta b^2$ and $\cos\omega=-\delta$. Thus
$$
 \boxed{\bar J/\bar E=-\cos\omega\,(1-\cos\omega).}
$$
Swap the first two entries to reverse the sign. This ratio uses site steps per update in the modal convention. No absolute wave amplitude, time unit or strength has been chosen.

To compare with a pure one-way wave at this harmonic, use the derivative of the continuous dispersion relation sampled by the ring, $v_g=U\sin k/\sin\omega=\sqrt3 U/(2\sin\omega)$. Direct substitution of $H_j=A\cos(kj-\omega n)$ gives $\bar E=A^2\sin^2\omega/2$ and $\bar J=A^2U\sin k\sin\omega/2$. Define $\eta=|\bar J|/(\bar E |v_g|)$, equal to one for a pure traveling harmonic. It measures net transport relative to such a wave. It is dimensionless.

For zero global work per change, let $x=D^2/(S^2/3)>0$, $c=\cos\omega$. The global work condition gives $\delta=-2c(x+3)/(x+9)$. Using $\bar E=(D^2+S^2/3)/3$ and $\Omega=4\delta DS/3$,
$$
 \eta=8|c|\sqrt{1-c^2}\frac{\sqrt{x}(x+3)}{(x+1)(x+9)}
 \le\frac{4\sqrt{x}(x+3)}{(x+1)(x+9)}\le\frac{\sqrt3}{2}<1.
$$
The first bound uses $2|c|\sqrt{1-c^2}\le1$. Subtract the square of the middle expression from $3/4$ to obtain $(x-3)^2(3x^2+14x+27)/[4(x+1)^2(x+9)^2]$. Even allowing cancellation between different edges, the tested pulse cannot produce a pure one-way harmonic when each change preserves global StepInv. The stronger historical conditions below narrow this range further for edgewise cancellation.

## 4. What the historical stress window permits

For historical affinity $p$ on the two unchanged bonds and $q=1-p$ on the other four during the pulse, test $U=c_A^2wp$, $V=c_A^2wq$. The edgewise result requires
$$
 c_A^2w=\frac{2}{2-p},\qquad \delta=\frac{4p-2}{2-p}.
$$
This is a constraint on the **observed** weights, never an instruction to tune a speed or a weight. For an incoming historical deviation $d(1,-1,0)$ repeated, use $d>0$, threshold $h=S_c/d$, and original coupling $\kappa>0$. In the branch with both $A=1-3\kappa p$ and $T=1-\kappa(1+p)$ positive, the normalized stresses of the two high and one low site per triple are
$$
 (3p,2p),\quad (A(1+p),2Aq),\quad (3pAT,2pAT).
$$
The strict pulse window is $\max(2p,2Aq,3pAT)<h<\min(3p,A(1+p))$. Eliminating $h$ by comparing every lower and upper bound gives
$$
 \max\left(0,\frac{2p-1}{3p(1+p)},\frac{2-5p}{6p(1-p)}\right)
 <\kappa<\frac{1-p}{3p(1+p)},\qquad \frac13<p<\frac23.
$$
Indeed $A(1+p)>2Aq$ forces $p>1/3$, and the last upper bound on $\kappa$ must exceed the second lower bound, requiring $p<2/3$. In this range the upper bound also exceeds the third lower bound since $2(1-p)^2-(2-5p)(1+p)=p(7p-1)>0$. The upper bound guarantees $A,T>0$ and the degree averaging test. Thus this is a genuine open window for the historical step. Exclude $p=1/2$ for conversion.

### Eliminate even the orientation parameter

Use one repeated triple and orient the edges $01,12,23$ in cyclic order. At the unequal step the historical exports are $\kappa A d(2p,-q,-q)$ with $q=1-p$. For measured historical transfer, or its common affine stored-energy conversion, form
$$
 \rho=\frac{J_{01}+J_{12}+J_{23}}{J_{01}}=1-\frac{q}{p}.
$$
These $J_{ij}$ refer to historical transfers. The output $\bar J$ below refers to the wave. A strict window gives $-1<\rho<1/2$, excluding zero for a nontrivial pulse. The same $W=w\,\mathrm{LinkAct}$ comparison forces $V/U=1-\rho$. The edgewise zero-work requirement $U+2V=2$ then gives
$$
 U=\frac{2}{3-2\rho},\qquad
 \boxed{\cos\omega=\frac{-2\rho}{3-2\rho},\qquad
 \bar J/\bar E=\frac{6\rho}{(3-2\rho)^2}.}
$$
The current formula uses the observed incoming shape $a=-2b$. Reverse the sign for $b=-2a$. These are two predictions from the same input ratio. They require independent measurements of the historical transfers and outgoing wave. Deriving both from the postulated strength relation and treating their agreement as independent verification would be circular.

In the edgewise branch it follows that $-2/5<\delta<1/2$. The directionality reduces to
$$
 \eta=\sqrt3 |\delta|\sqrt{1-\delta^2}<3/4.
$$
The supremum is approached as $p$ tends to $2/3$ from below with the other necessary equalities respected. This sharp bound belongs to the displayed strict window. Neither that window nor the energy constraints select the actual input.

## 5. Check against the earlier four-site comparison

In the original opposite-site mode $H_1=(a,b,-a,-b)$ with $H_0=\ell H_1$ and strengths $(U,V,U,V)$ on the pulse, nonzero conversion needs $a^2\ne b^2$ and $U\ne V$. The two works are $(V-U)(a+b)^2\ell$ and $-(V-U)(a+b)^2(2-2V-\ell)$. For each to vanish requires $\ell=0$ and $V=1$. This lies outside the earlier sufficient range $U,V<1$, yet the exact nonconstant spectra $2U,2U,4U$ before and $2U,2V,2(U+V)$ during the pulse place all three modes in the strict oscillatory interval when $0<U<1$, $V=1$.

The same four-site calculation allows an additional alternating component. Let $H_1=(a,b,-a,-b)+(t/2)(1,-1,1,-1)$, $s=a+b$, with $s_0,t_0$ defined likewise for the previous slice. A constant displacement can be ignored. The two changed edge drops at the middle slice are $s-t,-s-t$. The pulse gives $s_2=2(1-V)s-s_0$ and $t_2=2(1-U-V)t-t_0$. Both total works vanish precisely when
$$
 s_0 s+t_0 t=0,\qquad (1-V)s^2+(1-U-V)t^2=0 .
$$
For nonzero conversion of the opposite-site component $s\ne0$. If both drops are nonzero then edgewise zero work forces $s_0=t_0=s_2=t_2=0$, hence $V=1,t=0$. If $t=\pm s$, edgewise zero work requires and suffices that $s_0\pm t_0=0$ with the matching sign and $U+2V=2$. The latter is possible within the earlier strict range. Projection onto the opposite-site component commutes with this alternating stencil. Cross terms with the checkerboard cancel on summing the restored loop current by half-turn parity. The new component does not change the signed mean current of the original opposite-site solution, although the full polygon of consecutive readings need not keep its winding.

**Status.** The four- and six-site constructions are separate conditional comparisons. The results preserve the ER200 conditions and leave P1 paused. The exact algebra and the previous-pulse controls can be checked with `python3 -I -B check_work.py`.
