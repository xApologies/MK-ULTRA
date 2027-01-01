# Can passive transport yield any free ER wave?

This strengthens the [occurrence tests](occurrences.md). The result concerns a specific, broad readout of the saved trajectories. It does not assume that a physical gravitational perturbation has this form.

Let $B_n$ be the six-by-36 site membership matrix. Give each occurrence an initial strength $a_i$ carried unchanged on its path. The strengths may be real or complex. They may also be independent vectors because the following argument applies separately to every aligned component. When the recorded phase is used as the full space-time frame $F_{j,n}$ of [the transport test](transport.md), the phase comparison factors cancel after alignment. This differs from removing only the spatial frame in §3 of the occurrence tests. Use
$$
 Y_j(n)=d_{N_j(n)}(B_na)_j,\qquad N_j(n)=\sum_i B_n[j,i].
$$
The two populations are 5 and 8. The factors d may depend on population only. This includes summation, arithmetic mean and the normalized equal-amplitude projection with $d_N=1/\sqrt N$. No new physical coefficient is introduced. No per-class reweighting, external alternating sign, or exchange of strength is allowed in this comparison.

## 1. Finite observation without a periodic extension

On the actual 18 cuts use only interior wave equations, $n=1,\ldots,16$. Put $t=x^2$ with $0<t<1$ and use the [scalar comparison](rigidity.md) convention for $D,W_n$. If $Y_n=S_na$, stack the following matrices,
$$
 3(S_{n+1}+S_{n-1}-2S_n)+D^TW_n D S_n.
$$

For the sum $S_n=B_n$, rank is 36 on every route. Thus the only input solving the homogeneous wave recurrence is zero. For the mean, divide each row by its population. Rank is 35 with all equal inputs in the kernel. Only a uniform constant remains.

Here is a certificate for the full open interval. Use the first five rows of each block, and the first 35 columns for the mean or all 36 for the sum. Skip the first stacked row, except for mean cases 3 and 7 where we skip nine and six rows respectively. These are only choices of a minor for proof. From the remaining rows take the successive independent rows at $t=0$ in their given order. This yields a square matrix $A(t)=(1-t)A_0+tA_1$ with $A_0$ invertible. If $p_j$ are the coefficients of the characteristic polynomial of $A_0^{-1}A_1$ in descending order beginning at $j=0$, then
$$
 \frac{\det A(t)}{\det A_0}
 =\sum_{j=0}^{m}(-1)^jp_j(1-t)^{m-j}t^j,\qquad m=\dim A_0 .
$$
The [rational check](checks/check_window.py) verifies $(-1)^jp_j\ge0$ for every coefficient of each of the fourteen certificates, and $p_0=1$. The determinant never vanishes on the open interval. The endpoints are used only to compute polynomial coefficients.

## 2. Every population-only normalization on the repeated cycle

**Claim.** On each of the seven repeating routes, every wave of the displayed passive form with nonzero real $d_5,d_8$ is spatially uniform and constant. A nonzero constant requires $5d_5=8d_8$. This criterion is also sufficient by taking equal strengths. The claim includes the isometric averaging convention, for which no nonzero wave remains.

**Proof.** In the coordinates $j-n\bmod6$ the single-step state permutation acts on 36 keys, one per occurrence. Each key consists of the relative position, two previous move/wait symbols and the inherited class. Class advances by one. Relative position decreases by one for a wait and two for a move. All cycles have length 9 or 18. Thus a repeated movement record and passively carried strengths give a periodic Y. The [exact spectral check](checks/check_carrier.py) uses the archived tables through [the common replay](checks/check_occurrences.py).

Decompose into symmetric and antisymmetric parts under translation through three sites, with signs $\sigma=1,-1$. On the first three components define $P_\sigma(a,b,c)=(\sigma c,a,b)$ and $D_\sigma=I-P_\sigma^T$. For a moving-frame temporal factor $z^n$, $z^{18}=1$, the wave equation reduces to
$$
 A_\sigma(z)=zP_\sigma+z^{-1}P_\sigma^T-2I+
 D_\sigma^T\operatorname{diag}(1,t,1)D_\sigma/3 .
$$
This is obtained by writing the physical field as the n-fold forward site shift of the moving-frame triple with the indicated opposite sign. Every temporal character must separately satisfy the wave equation because the coefficients are constant in these coordinates.

### Even under the half-turn

$$
 z^3\det A_+(z)=(z-1)^2(z+1)^2[3z^2-(2+t)z+3]/3 .
$$
The extra factor would require $z+z^{-1}$ strictly between $2/3$ and 1. Among the eighteenth roots the nearest bracketing values are $2\cos(80^\circ)$ and $2\cos(60^\circ)=1$. Only $+1$ and $-1$ remain, with kernels the constant and $e=(2,-1,-1)$ respectively.

For the even part average opposite copies of each key, leaving the 18-key quotient. A cycle of length 9 has no alternating character. The alternating profile of an 18-cycle is obtained by summing $(-1)^k$ over cycle indices k at each residue. Up to a common sign the profiles on routes 1, 2, 3, 5 and 7 are $(3,-4,1),(1,-2,1),(1,-2,1),(-1,4,-3),(1,-2,1)$. None has first entry equal to minus twice the third. Those two residues both have population 5. Hence no allowed scaling produces the required e. This excludes even a single aligned copy of the saved carrier from such passive data.

For the constant character an 18-cycle has counts $(5,8,5)$. The two 9-cycles on routes 4 and 6 have counts $(3,4,2)$ and $(2,4,3)$. Equality of the first and third entries forces equal coefficients for those cycles. A nonzero uniform value then requires $5d_5=8d_8$ in every case.

### Odd under the half-turn

Let $p=-27z^3\det A_-(z)$. The resultant of $p$ and $z^{18}-1$ in z is
$$
 -1024(t-3)(t+3)(t+39)^2(25t-3)^2 f(t)^2g(t)^2,
$$
where
$$
 f=361t^3+8910t^2+40149t+50517,\qquad
 g=5329t^3-9882t^2-12339t+22383 .
$$
Here $f>0$ and $g>22383-9882-12339=162$. The sole possible exception is $t=3/25$, derived by elimination. It is tested rather than selected. The common factor in z there is $z^2+z+1$. For $z=\eta=\exp(2\pi i/3)$ the kernel is generated by
$$
 h=(475-57i\sqrt3,\ -299+75i\sqrt3,\ 326)^T .
$$

For every cycle of the 36-key permutation, take the column whose entry i sums $\eta^{-k}$ at relative position i minus that sum at position $i+3$. These columns span the available odd amplitudes at this harmonic, by Fourier projection on each cycle. Their ranks by route are $1,1,1,2,1,2,1$. The target before scaling is proportional to $\operatorname{diag}(1,w,1)h$ for real $w=d_5/d_8$. For each route take the first independent columns in cyclic enumeration and append this target. The leading square determinant is affine in w. The real and imaginary coefficient equations have nonzero two-by-two determinant on every route, verified exactly in the spectral check. Thus the target never lies in the span. Conjugation handles the other cube root. This proves the claim.

## Interpretation

The rank and spectral tests grant the actual linked trajectories. Neither question depends on whether native D4 gates can select the saved route. Carrying extra constant vector entries on the same paths and summing them separately cannot help. Internal evolution, class-dependent comparisons with update parity, interactions or a curvature response can evade the assumptions. In particular the previous reconstruction of the scalar wave used an evolving class comparison and update parity.
