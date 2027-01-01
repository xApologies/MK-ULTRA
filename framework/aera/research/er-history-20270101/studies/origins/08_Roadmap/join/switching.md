# Which changing ER network can carry the wave?

This note derives two different results from the same incidence rules. Symbols in the sampling calculation count the parameter of the Markov process. No physical duration per native tick is assigned. The word "mean" below can refer to a probability or a spatial average of two amplitudes. They are different operations.

## 1. A precise intersection between the two incidence rules

Use r19 (32.183–185), (32.190–192), (32.354–361) and the recovered Science 01 foam notes (source keys aera_8817, aera_8820 L10–27). Take a single admitted edge with externally supplied context, positive opening and closing rates $a,b$ in inverse parameter units. Put $r=a+b$, $f=a/r$. If context is frozen over a parameter interval $h>0$, the exact probability of activity updates by

$$
p' = f+(p-f)e^{-rh} = p + P(1-p)-Qp,\qquad
(P,Q)=(1-e^{-rh})(a,b)/r.
$$

Indeed $dp/ds=a-rp$. This formula also gives the two conditional probabilities by starting at zero or one. The r19 real-valued update agrees for every input with no clipping and no neighbor term exactly when its two propensities equal $P,Q$. Evaluate at both endpoints for necessity. Hence the intersection at fixed $h$ is exactly $P,Q>0$, $P+Q<1$, with unique inverse $r=-\log(1-P-Q)/h$, $(a,b)=r(P,Q)/(P+Q)$. An unknown $h$ leaves only the products $ah,bh$. If one rate vanishes take the corresponding limit. Instantaneous forgetting ($P+Q=1$) is impossible at finite rates in finite time. Alternation ($P+Q>1$) has negative slope and fails even for time-dependent externally given integrable nonnegative rates, since the difference of two solutions is multiplied by $\exp[-\int r]$.

For the Science 01 fixtures the pair $(1,1)$ is excluded and $(1/4,1/4)$ gives $ah=bh=\log(2)/2$. These claims concern a mean given exogenous piecewise constant context. The archive keeps the binary process and clipped activation distinct. Neither this calculation nor the mean identifies a sample path or the joint transitions of several edges. A threshold applied to a mean has different semantics than a threshold on a bit.

## 2. A stable option if the wave actually sees the probabilities

Assume a fixed finite vertex set, constant rates for each edge, constant symmetric base weights, no threshold deletion and wave weights equal to the products of those weights and the computed probabilities. This last identification is an explicit test, since (32.358) uses squared base weights in a different statistic. Assume $s>0$ and write $D_n=s^2 L_n$ for the scaled Laplacian. On the complement of the stationary kernel, suppose $0<D_\infty<4I$. A connected limit allows removal of the spatial constant. With all rates positive on all possible links, disconnected stationary components are disconnected throughout. The fixed kernel's solutions are affine in depth and require zero initial velocity for bounded motion.

Define $T_n=\left(\begin{smallmatrix}2I-D_n&-I\\I&0\end{smallmatrix}\right)$ on the two adjacent time slices. The limiting matrix $T$ is diagonalizable with unit-modulus roots by diagonalizing $D_\infty$ one mode at a time. Both positive and negative powers are bounded by some $M$. The exact mean law gives $\|T_n-T\|\le C e^{-\eta n}$ with $\eta=h\min r>0$ for common sampling interval. In coordinates $y_n=T^{-n}x_n$, the free equation becomes

$$y_{n+1}=(I+E_n)y_n,\qquad \|E_n\|\le M^2 C e^{-\eta n}.$$

The product is bounded by $\exp[M^2 C/(1-e^{-\eta})]$. Summing its successive differences gives convergence with tail $O(e^{-\eta n})$. Each factor has determinant one so the limiting finite matrix is invertible. Thus the evolving wave is asymptotic to a fixed-graph oscillation with a definite, history-dependent amplitude and phase. This is a fixed-size stability proof, including noncommuting Laplacians. It supplies no uniform continuum bound at a closing gap. It does not say that a random wave equals the solution on the mean graph.

## 3. A sharper exclusion for an instantaneous stochastic graph

**Claim.** Let an autonomous, stationary finite Markov chain choose the instantaneous symmetric matrices $D_i$ on a common finite real space. Let every one-step transition have positive probability. Use the unforced two-slice wave exactly as above, with the current state $i$ selecting $T_i$. If the $D_i$ differ on this space, the wave fails uniform second-moment boundedness. On every common irreducible real orthogonal block where they differ there is exponential growth of the expected squared two-slice norm for any nonzero deterministic input there. This holds even if each frozen matrix separately lies in the strict stable band. A finite irreducible continuous-time chain sampled at any fixed positive interval meets the positivity condition, since any finite connecting path can occur within that interval with a positive probability of no subsequent jump.

**Proof.** Split into simultaneous invariant blocks by successively taking orthogonal complements. Symmetry makes each complement invariant. Fix one irreducible block $U$ on which $A_i=2I-D_i$ differ. The family $T_i$ acts irreducibly on $U\oplus U$. Indeed an invariant subspace is also invariant under the inverses, which exist. Its first and second coordinate projections coincide because the second output is the first input. The common projection is invariant under every $A_i$ and hence full for any nonzero subspace. Now

$$
T_iT_j^{-1}-I=\begin{pmatrix}0&A_i-A_j\\0&0\end{pmatrix}.
$$

Thus the subspace contains a nonzero $(v,0)$. Acting by an inverse gives $(0,-v)$, and subtracting the vertical part of $T_i(v,0)$ gives $(A_i v,0)$. Horizontal vectors in the subspace therefore fill $U$, proving the assertion.

For transition matrix $P$ define the backward second-moment map on tuples of symmetric matrices by
$$
(\mathcal B H)_i = T_i^T\left(\sum_j P_{ij}H_j\right)T_i .
$$
Normalize its output by its summed trace on the compact convex set of positive semidefinite tuples of summed trace one. The denominator is positive. The finite-dimensional fixed-point theorem gives an eigentuple $H$ with eigenvalue $\rho>0$. If $K$ is the common kernel intersection, positivity of every transition gives $\ker H_i=T_i^{-1}K$. Since $K\subseteq\ker H_i$ and their dimensions agree, all kernels equal $K$, invariant under every $T_i$. Irreducibility forces $K=0$.

Let $d=2\dim U$. Take log determinants and use $\det T_i=1$. With stationary probabilities $\pi_i>0$,
$$
d\log\rho=\sum_i\pi_i\left[\log\det\left(\sum_j P_{ij}H_j\right)-\sum_j P_{ij}\log\det H_j\right]\ge 0 .
$$
The second derivative of log determinant in a symmetric direction $Y$ at $H>0$ is $-\|H^{-1/2}YH^{-1/2}\|_F^2$. Equality forces all $H_j$ identical. It would give $T_i^T H T_i=H$ for every i. Then $T_i T_j^{-1}$ would preserve that positive norm, whereas its powers are unbounded by the displayed nonzero shear. Hence $\rho>1$. Conditioning on the current state and iterating gives
$$
\mathbb E[x_n^T H_{i_n}x_n]=\rho^n\mathbb E[x_0^T H_{i_0}x_0].
$$
Finite upper and lower eigenvalue bounds give the result. This is a statement about an ensemble second moment. It makes no assertion of exponential growth on every sample path.

**Decision criterion.** On a proposed common invariant sector, under full-support exogenous switching, bounded mean square for all two-slice data requires identical scaled Laplacians on that sector, with eigenvalues strictly between zero and four. These conditions suffice. The affine and alternating endpoint exceptions need separate initial restrictions. A hidden sector can grow while a projection that annihilates it stays bounded. Physical admissibility then requires checking its decoupling under interactions and readout. Feedback, constrained transitions, changing Hilbert spaces, extra transport between steps and genuinely different kinetic laws lie outside the proof. This is a test of a proposed extension of U3. It leaves fixed-graph U0–U3 intact.

## 4. One concrete moving family, including the exact stable subspace

Use the original six-neighbor periodic paired comparison, Science 01 aera_8820 L33–47. The intercell routing A preserves the two layers and B mixes them equally. Their row and column sums agree. The internal link has weight $1/2$. A common field on the two layers therefore propagates with $\lambda(q)=4\sum_i\sin^2(q_i/2)$ on every path. More generally any balanced routing on each bond, even with correlations and memory, preserves that subspace. Its two-slice sum and difference variables decouple because the matrices are doubly stochastic up to the bond strength. For homogeneous switching of all bonds together, the difference sees $1+\lambda$ on A and $1+6$ on B.

Use the archived diagnostic coefficient $s=1/2$ and an axial $q=(\pi/2,0,0)$ on a grid divisible by four. Both graphs have maximum degree $13/2$, so $2s^2D_*=13/4<4$. The mean sees $\lambda=2$ in both states. The hidden two matrices have top left entries $5/4,1/4$, both strictly elliptic. As a test combine the previously supplied quarter-switch probabilities with A/B routing. This is a new joint law for a control, with no claim of physical selection. Its moment operator on the two triples $(x^2,xy,y^2)$ has characteristic polynomial
$$
p(t)=t^6+9t^5/32-319t^4/512-747t^3/1024-319t^2/1024+9t/128+1/8 .
$$
Here $p(1)=-3/16$, and the leading positive root is about 1.06287592 per step. Starting with unit covariance for the two hidden histories independent of stationary routing, the expected squared norm grows from 2 to 126.65486 at 64 steps, while the common sector stays bounded. See check_switching.py for exact enumeration of short paths and direct lattice and moment checks.

**Continuum on this protected comparison.** With step length $\epsilon\ell$, duration $\epsilon\tau$, bounded physical momenta and $0<s<1/\sqrt3$, the common, nonconstant, positive-frequency branch has
$$
\omega = \frac{s\ell}{\tau}|p|\left[1+\frac{\epsilon^2\ell^2|p|^2}{24}\left(s^2-\sum_i\hat p_i^4\right)+O(\epsilon^4|p|^4)\right].
$$
Expand the exact sine relation. On a bounded momentum ball the remainders are uniform by the Taylor bounds for sine and arcsine, with the zero frequency taken by continuity. The multiplier error in evolution at bounded sampled time is at most time times the frequency error by the elementary exponential difference inequality. The same bound holds in the Fourier norm for prepared data, exactly independently of routing. For a finite periodic box keep the box fixed and refine the grid, or work on the infinite lattice with band-limited data. This is a controlled long-wave comparison, without a native lattice selection or calibration. Two layers here give one stable scalar, not two polarizations. At the same wavenumber the difference in radial group velocity between the axial and body-diagonal rays divided by leading speed is $-\epsilon^2\ell^2|p|^2/12+O(\epsilon^4|p|^4)$. The leading contrast eliminates the time-stepping coefficient. Physical orientation, length, and the relevant stencil still require independent selection before this becomes a forecast.

**Context.** The second-moment method has standard precedent in [Costa and Fragoso, 1993](https://www.sciencedirect.com/science/article/pii/S0022247X83713417). The strict expansion argument here uses the special two-slice shear, and is proved above. The source record already excludes some deterministic schedules. The new conclusion concerns all full-support transition matrices on a varying block.

## 5. How to locate the surviving fields without guessing a partition

Let $L_i$ be the supplied symmetric Laplacians on $N$ fixed sites. Select any one, $L_0$. Compute
$$
\mathcal S=\bigcap_{i,\ 0\le j<N}\ker[(L_i-L_0)L_0^j] .
$$
This is the largest common invariant subspace on which all the graphs act identically. Cayley–Hamilton gives invariance under $L_0$ including the final power. The zeroth test then gives invariance and equality for all $L_i$. Conversely any such subspace passes every test. Equivalently keep precisely the vectors in each $L_0$ eigenspace that lie in every difference kernel, and sum these spaces. Subject to the frequency endpoint qualifications in §3 this identifies the stable sector of the proposed Markov comparison.

When individual changes toggle single positive undirected conductances, each difference is proportional to $(e_i-e_j)(e_i-e_j)^T$ and every surviving amplitude is constant along that bond. Collapse each connected component of the switchable bonds into a block. The **whole** block-constant subspace is invariant exactly when the total baseline weight from a site into each other block is the same for all sites in its own block. Evaluate the Laplacian on the indicator of each block to prove necessity and sufficiency. This is the unnormalized Laplacian version of the equitable mechanism of (32.514–515). The quotient must still be compared to the actual Helicon operator, including the degree convention. If every bond of a connected support can toggle independently, only the uniform field remains. There is then no stable positive-frequency wave in this model. Correlated reroutings such as §4 are a genuine alternative. They can change microscopic links while leaving every visible mode in the common subspace.

For the paired 4-cube control of §4, the 64 common fields survive. The hidden fields survive the two global routings only at $\lambda=6$. This happens when the three cosines sum to zero. Either all three vanish (8 indices), or they are a permutation of $(-1,0,1)$ (12 indices). Thus there are 84 common directions and 83 after removing the constant. This number changes when additional switches are allowed. No two-mode physical count follows.
