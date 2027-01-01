# The two dimensions of the crossing plane under the wave equation

**Result.** The linked movements support an exact order-three action on the shared contrast plane. In the direct scalar site interpretation there is precisely **one** real free wave in that plane returning after 18 updates, up to amplitude. It is the recorded signed wave. A stronger symmetry test rules out any equivariant linear response from this plane to an undriven scalar wave on the same cyclic record, even a response that uses many cuts. Neither statement excludes a distinct internal tensor degree of freedom.

Sources are r19 Gravity (2.2–5), Graviton (1.130–131), §1.42 and (1.277–280), GR QMO canonical lines 53610–53683, 63307–63319 and 63962–63982, and the ER–Time Shell checkpoint §7.1. The calculation uses the graph part of the free recurrence on the prescribed changing strengths of the exploratory branch. A change in those strengths in the perturbation would add terms. The [exact checker](checks/check_rotation.py) uses the [site table](input/joint_history.csv), [linked histories](input/strand_history.csv) and [seven routes](input/decisions.csv).

## 1. Which operation actually turns the plane?

Let $i$ index the 36 linked occurrences, $t_i=\lfloor i/2\rfloor\bmod3$ be their reconstructed starting class in the archived convention, and $r_i(n)=t_i+n\bmod3$ their current class. The two-dimensional space
$$
 K=\{z_i=u_{t_i}\ :\ u_0+u_1+u_2=0\}
$$
is the crossing kernel of saved route 5. It is shared by all seven routes even though route 7 separately has a larger kernel. Write $u_t=(\cos(2\pi t/3),\sin(2\pi t/3))c$ for a two-component real column c. Let R turn columns counterclockwise by $120^\circ$.

Consider forward cyclic shifts $(j,n)\mapsto(j+d,n+m)$ on the six sites and 18 steps, with a common relabeling of whole linked tracks. This tests a periodic record without a privileged origin. It preserves the order of events, all local signed fields, and all move and wait increments. The cumulative columns measured from the initial event are rebased under a change of origin. Arbitrary labels and their starting frame are not absolute observables in this test.

The low-link pattern forces $d=m\bmod3$ and the signed wave requires even m. Then $Z_{j+d}(n+m)/Z_j(n)=\exp[-i(2d+m)\pi/3]=1$. All other site quantities match. All 18 shifts satisfying these conditions lift to the linked tracks on each route. For each shift the 36 shifted track words, including their sites, are distinct and specify a unique permutation. The checker finds
$$
 t' = t-m\pmod3,\qquad r'(n+m)=r(n),\qquad c'=R^{-m}c .
$$
Indeed a pushed-forward assignment reads $u'_{t'}=u_{t'+m}$. The shift $(1,4)$ generates the 18 shifts and gives $R^{-1}$ on K. This has the same matrix as the passive tensor action at $\psi=\pi/3$ in (1.131). But the shift also moves the clock by four steps and **returns the recorded phase unchanged**. If a fixed time origin is required, only site shifts 0 and 3 remain, both acting as the identity on K. Relabeling tracks without moving any site or step is also trivial because all full tracks differ. Anchoring the first event can remove symmetries. No claim is made that the finite shifts exhaust possible operations on unseen internal fields.

Even assigning $\psi=\pi/3$ to the generator would leave the identical sampled action for all winding numbers $2+6k$. Continuous rotation of transverse axes and its independent native generator need the §1.42 test. A continuous action by permutations of finitely many labels alone is constant on a connected rotation group.

## 2. An exact spatial realization

Let $B_n$ sum the occurrence values at each site before update n. On K the saved inventory gives
$$
 (B_nz)_j=-u_{2-j\bmod3}.
$$
The image is the plane $E=\{(a,b,c,a,b,c)\ :\ a+b+c=0\}$. This is the real spatial harmonic of wave number $2\pi/3$ on the site ring. The map is independent of n, so the same passive assignment gives a constant spatial pattern. A standing pattern of this kind cannot by itself provide the observed sequence. If instead the coefficients in K can evolve, the map gives a unique lift for every wave in E.

Write $S$ for the site shift $(SH)_j=H_{j-1}$. Let V have rows $(\cos(2\pi j/3),\sin(2\pi j/3))$. Then $V^TV=3I$, $SV=VR$ and $B_n$ intertwines the class turn $R^{-1}$ with S. We use $R$ on the site coordinates below, where this reversal of convention is essential.

## 3. The one-period wave test

Use the measured strong and weak wave weights $K_j=c_A^2 W_j$ equal to $1/3$ and $x^2/3$ respectively, $0<x<1$. Here $K_j$ is an edge weight, distinct from the plane K. The weak bonds have $j-n=1\bmod3$. The unforced wave at fixed bridge sequence obeys
$$
 H_{n+1}+H_{n-1}=(2I-L_n)H_n,
$$
where $L_n$ is the weighted graph Laplacian. The space E is invariant. At step zero its cosine column has eigenvalue 1 for $L_0$, since that column is equal at the weak endpoints. Its sine column has eigenvalue $(1+2x^2)/3$. Thus
$$
 (2I-L_n)V=V A_n,\qquad A_n=R^n A R^{-n},\qquad
 A=\operatorname{diag}(1,\beta),\qquad \beta=(5-2x^2)/3>1.
$$
The measured wave $q_n=2(-1)^n VR^n e_1$ is a solution. Averaging the three instantaneous Laplacians on E gives $((2+x^2)/3)I$. Using that average instead of the ordered updates leaves residual $(x^2-1)q_n/3$ in the wave equation. This tests averaging over **time**, a different operation from averaging angular samples at a given crossing.

In moving coordinates $H_n=VR^n y_n$ the recurrence is $R y_{n+1}+R^{-1}y_{n-1}=A y_n$. The characteristic polynomial for the four-dimensional two-slice system is
$$
 \det(r^2 R-r A+R^{-1})
 =(r+1)^2\left(r^2-\frac{2+x^2}{3}r+1\right).
$$
At $r=-1$, $R+A+R^{-1}=\operatorname{diag}(0,\beta-1)$ has one-dimensional kernel. The second algebraic copy is a growing generalized solution,
$$
 y_n=(-1)^n\left[(1-\beta)n e_1+\sqrt3\,e_2\right].
$$
It cannot return after 18 steps. This growth applies to the prescribed-graph linear recurrence. The coupled evolution can have a different stability test.

The other roots are $e^{\pm i\theta}$ with $\cos\theta=(2+x^2)/6$. Writing $a=x^2$, direct expansion gives
$$
 \cos(3\theta)+1=(a-1)^2(a+8)/54>0,
 \qquad
 \cos(3\theta)+23/27=a(a^2+6a-15)/54<0.
$$
The resulting open interval contains none of $-1,-1/2,1/2,1$, the only options if $e^{18i\theta}=1$. As $R^{18}=I$, returning in the moving frame and in site coordinates are equivalent. The 18-step fixed space is exactly the line of q. The other roots provide real oscillations with different frequency, so two unrestricted initial coordinates cannot be counted as polarizations of this wave. At $x=1$ the obstruction changes because the bridges become uniform. That endpoint is outside the recorded branch.

## 4. Two tests of the rotation claim

**An instantaneous action on all solutions.** Suppose a linear map $T_n$ on the two site coordinates at each time takes every solution to a solution on the same strengths. The two initial slices are independently specifiable. Comparing their coefficients gives $T_{n+1}=T_{n-1}$ and $T_{n+1}A_n=A_nT_n$. As $A_{n+3}=A_n$, the equation at $n+3$ also gives $T_n A_n=A_n T_{n+1}$. Hence $T_n$ commutes with $A_n^2$. Positivity of $A_n$ makes it commute with $A_n$ and forces $T_{n+1}=T_n$. A matrix commuting with A is diagonal in its two distinct axes. Commutation with $RAR^{-1}$, which has a nonzero off-diagonal entry, forces identical diagonal entries. Only scalar maps remain. There is no nontrivial continuous rotation of this direct site plane that preserves every solution on the ordered sequence. This argument needs no periodic boundary condition.

**Any linear response respecting the displayed cyclic shifts.** Suppose the input lies in K, and the output is a scalar site history satisfying the free recurrence with the same weights. Require the map to commute with the simultaneous input and output relabelings in §1. This argument allows a nonlocal rule with memory. The shifts $(3,0)$ and $(0,6)$ act trivially on K. The output must therefore be spatially half-turn even and repeat after six updates. Its uniform part has zero second difference and must be constant. Its mean-zero part lies in E, so §3 restricts it to the q line. The generator $(1,4)$ fixes both the constant and q, whereas $I-R^{-1}$ on K has determinant 3. A linear map intertwining those two actions must vanish. The same result applies to the derivative of an equivariant rule at an invariant background under the same assumptions. A privileged initial datum, a drive or perturbed strengths needs a separate test. With anchored time the cyclic argument need not apply.

**What a tensor extension would change.** If an independently justified output pair itself transforms under $(1,4)$ by $R^{-1}$, a response $q_n Mc$ is allowed by this discrete test exactly when $M$ commutes with $R^{-1}$. Such matrices have form $aI+bJ$ where J is a quarter turn. Every nonzero one has rank two because its determinant is $a^2+b^2$. These letters describe the full set of possibilities. No choice has been made for a coupling or a basis. The free graph recurrence then applies to each component. Yet the finite relabeling of the input does not require the output to possess this additional tensor action, and the zero map still obeys the relation. A physical conclusion needs an independently supplied, nonzero generation and receiving law on an admissible gravitational state.
