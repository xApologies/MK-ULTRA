# Which phase carries a transfer prediction?

**A local prediction exists in the traveling wave sector.** At a site let $a=H_j[n]$ and $b=H_j[n-1]$. Label the ring in the direction the weak bond pattern advances. Subject to the wave conditions below, the fraction of incoming modal energy moving to $j-1$ is
$$
 \boxed{p(a,b)=\frac{(2a-b)^2}{7a^2-10ab+7b^2}.}
$$
Only the last two readings are used. The marked phase suffices for the fraction. Direction additionally needs the orientation of the traveling pattern. Turning this fraction into the native Unit-String transition requires a separate correspondence. The complex path phase alone cannot select this fraction.

## 1. Derivation from incoming data

Use the unforced symmetric graph recurrence in r19 (1.46–53), QMO 53635–53683, with a repeated mean-free triple. Define $K_j$ to include the squared graph speed, $g_j=H_j-H_{j+1}$ and $v_j=(H_j^+-H_j^-)/2$. Consider the pure traveling sector for which the observed pairs at successive sites obey
$$
 R(a,b)=(-b,a-b),\qquad R^2(a,b)=(b-a,-a),\qquad R^3=I,
 \qquad K_j g_j=g_j/3 .
$$
The last force identity is required on both incoming slices. For a uniform $K=1/3$, this is the wavelength-three wave with step phase $\pi/3$ at arbitrary real amplitude and phase. Indeed the three current values sum to zero, so the Laplacian acts by one. The temporal step is $T(a,b)=(a-b,a)$ and $T^2=R$. Consequently $R$ commutes with the step and the traveling relations persist. Equivalently $H_j[n]=2h\cos(\varphi-(2j+n)\pi/3)$ for some observed amplitude and phase. This expression only parameterizes the sector.

The sign-reversing D2 comparison in the ER–Time Shell Integration checkpoint §7.1 also obeys these relations on its exact orbit. At depth zero the observed pairs in units of h are $(2,1),(-1,1),(-1,-2)$ repeated. Each weak bond multiplies a zero gap. All other bonds have $K_j=1/3$. The same force identity holds after each shift on this orbit. Arbitrary continuous phase changes need not satisfy D2. QMO 63307–63319 retains D2 as exploratory.

Use the symmetric endpoint allocation of the discrete invariant (2.7) from the preceding circulation study. At the incoming interval the stored amount and signed bond currents are
$$
 E_j^-=\frac12(a-b)^2+\frac14\sum_{e\ni j}K_e^- g_e^- g_e,
 \qquad J_j=\tfrac12 K_jg_j(v_j+v_{j+1}).
$$
Here $J_j$ is positive from j to $j+1$. The local wave work on each edge vanishes for uniform coefficients and on the exact weak-edge orbit because a changing coefficient has $g_e^-g_e=0$. Substitute the neighbors $R^2(a,b)$ and $R(a,b)$. The two gaps at $j-1$ and j are $b-2a$ and $a+b$, respectively. The centered velocity at j is $a/2-b$. The recurrence has eliminated the unknown outgoing slice. The result is
$$
 12E_j^-=6(a-b)^2+(a+b)^2=D,\quad
 -12J_{j-1}=(2a-b)^2=N,\quad -12J_j=(a+b)^2.
$$
Thus $E_j^-p(a,b)=-J_{j-1}$ and $E_{j+1}^-p(R(a,b))=-J_j$ on every translate. The outgoing amount computed by transfer equals the wave amount computed independently on the next interval:
$$
 D(a,b)-N(a,b)+N(R(a,b))=D(T(a,b)).
$$
Neither a future observation nor an input current is used. These are net transfers realized without simultaneous counterflow. If the sector is zero, the current vanishes and the fraction is undefined. Otherwise $D>0$ and the sharp bound is
$$
 5D-8N=3(a-3b)^2\ge0,\qquad 0\le p\le 5/8 .
$$
The upper endpoint is attainable at $a=3b\ne0$ in the uniform pure wave. The exact weak-edge orbit gives $p=(3/5,3/8,0)$ with cyclic shifts and incoming amounts proportional to $(5,8,5)$. It sends $(3,3,0)$ backward and retains $(2,5,5)$ in the same units. Negative scalar gradient flow alone would instead predict zero net flow across equal amounts.

## 2. What is retained in phase?

Put $G=a^2-ab+b^2$, which is preserved by T and R. The total incoming energy on the six sites is $3G$. Define the unit complex phase and its square by
$$
 Z=\frac{a+i(a-2b)/\sqrt3}{2\sqrt{G/3}},\qquad Y=Z^2,\qquad \xi=e^{2\pi i/3}.
$$
The real axis is picked out by the measured real field. Reversing the common field sign leaves Y unchanged. The real-linear transformations T and R multiply Z by $e^{-i\pi/3}$ and $e^{-2\pi i/3}$ respectively. Substitution gives
$$
 C_j=\frac{E_j^-}{3G}=\frac{3+\Re(\xi^{-1}Y)}{18},\qquad
 \frac{-J_{j-1}}{3G}=\frac{1-\Re(\xi Y)}{18},\qquad
 p=\frac{1-\Re(\xi Y)}{3+\Re(\xi^{-1}Y)}.
$$
The marked phase measures where within the oscillation the site lies. The coefficients follow from the symmetric allocation and recurrence. The formula depends on that convention. For the displayed D2 orbit $Y=\xi^{j-n}$. It distinguishes the two sites where the present field is $-h$ but the previous readings are $h$ and $-2h$.

Every same-step neighbor phase ratio and every fixed-site temporal ratio is constant on the traveling wave. Any homogeneous rule using only those relative phases, even their entire ordered past in this sector, therefore sees identical data at all sites. The three distinct fractions rule out such a mechanism. A marked phase is not invariant under arbitrary changes of the phase origin. In addition, reflecting the ring through site zero keeps its complete real record there yet interchanges its physical neighbors. A single local scalar history cannot identify the direction. An oriented pair check on the ring can distinguish R from its inverse for a nonzero field.

## 3. Why the existing complex interaction kernel does not fix the fractions

R19 (1.160–161) and QMO 54098–54145 give the interaction amplitude as the sum of products of transition amplitudes and accumulated phase factors. The real admittance in (32.464–470a), the conditional configuration lift and the optional norm-preserving update are distinct types. QMO 65581–65641 explicitly supplies no rule identifying those with the modulus square of the interaction kernel.

Test whether the actual packet rotation could by itself supply the missing dependence. If each interaction phase is the measured end-to-start phase ratio along a packet event, every path from state A to B has factor $Z_B\overline{Z_A}$. Hence on a common pair of endpoints
$$
 \mathcal K(B,A)= Z_B\overline{Z_A}\sum_{P:A\to B}\mathcal A(P).
$$
This holds on any admitted subset with the stated endpoints and convergent sum. It needs no assumption that projected paths concatenate freely. Any interference among the other amplitudes is inherited from their own data. The measured scalar phase supplies no *relative* phase between such histories.

The same obstruction applies to the half-angle lift at fixed full sites and elapsed update count on this ring. A backward move advances the phase by $\pi/3$ and a wait retreats by $\pi/3$. A path taking m moves in N updates has lifted angle $(2m-N)\pi/3$ before halving. At the same full endpoints and N, move counts differ by multiples of six. The angle difference is a multiple of $4\pi$, hence even the half-angle factors coincide. Collapsing opposite endpoints or elapsed times may discard this fact, and needs a declared quotient. An independent connection with genuinely path-dependent phase could evade the obstruction.

For a single move and a single wait with the positive fractions as raw amplitude weights, renormalizing squared moduli gives $p^2/(p^2+(1-p)^2)$. This sends the three observed fractions to $(9/13,9/34,0)$ and fails the test. The failure excludes this proposed identification only.

## 4. An exact cost of retaining distinct events under a norm test

Suppose the six input labels are orthonormal states, one scalar output amplitude is allowed per receiving site, and squared components must reproduce the two destination fractions. Even arbitrary phases cannot make this six-by-six map an isometry. For each moving sender j its column and that of $j-1$ overlap on exactly one output, $j-1$. Both contributions there are nonzero. Their inner product cannot vanish.

More generally suppose each receiving site has its own mutually orthogonal output subspace. Each single-overlap pair must use two orthogonal vectors inside that site's subspace. Four sites have two positive arrivals, counting retention, and the other two have one. The one-step output dimension is therefore at least ten. The bound is attained by assigning distinct orthonormal event labels to the six retentions and four moves, with coefficients of magnitudes $\sqrt{1-p_j}$ and $\sqrt{p_j}$ and the measured phase factors. Each column has norm one and the columns have disjoint supports. These square roots are forced only by this optional squared-component comparison. R19 (1.139–140) and QMO 53916–53966 require isometry on a supplied admissible sector. They do not declare six such site inputs or a measurement rule. The ten-dimensional construction is a one-step isometric embedding under stated assumptions, without a claim of a native unitary dynamics.

The exact checks are in [check_phase.py](check_phase.py).
