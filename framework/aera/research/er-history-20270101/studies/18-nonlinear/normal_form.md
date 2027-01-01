# A quantitative nonlinear confinement theorem

## 1. What is proved

Use the **full polynomial D2 equations** on the homogeneous six-cycle with no drive. All six links can evolve independently and the perturbations need not repeat at opposite sites. Subtract the constant field mean and set its uniform velocity to zero. A nonzero uniform velocity gives an exact drift.

Suppose the reduced linearization at the sign-reversing solution has 11 distinct simple elliptic pairs. This means 22 distinct multipliers of modulus one, none equal to $1$ or $-1$. Choose the member $\lambda_j$ of each pair realized by the oriented canonical coordinates of §2. The small-divisor tests are unchanged by conjugating individual pairs. Suppose $\lambda^k=\prod_j\lambda_j^{k_j}\ne1$ for every integer vector with $0<|k|_1\le N$, $N\ge3$. Then an initial error at most $\epsilon$ in linear normal coordinates stays below $2\epsilon$ for at least order $\epsilon^{-(N-1)}$ steps for small $\epsilon$. Section 4 gives a computable bound.

The [frequency proof](frequencies.md) implies the stronger duration
$$
 \log T(\epsilon)\ge c_\alpha\epsilon^{-\alpha}
 \qquad (0<\alpha<1/12)
$$
for each fixed exponent in this range and sufficiently small errors, at almost every pair in the simple elliptic region. This range uses the standard extremality theorem cited there. The self-contained argument gives the narrower range below 1/132. The constants depend on the actual point. This is effective stability on a neighborhood for long finite times. It does not prove an invariant neighborhood for all time, attraction, or a lifetime in seconds. The record does not specify a member of this region.

## 2. Put the exact map in moving coordinates

Use the [branch variables](frequencies.md). For the D1 potential V let $Q=(H,\sqrt I\,r)/h$, $p=Q-Q^-$ and $V_s(Q)=V(hQ_H,hQ_r/\sqrt I)/h^2$. The D2 map is the kick $p'=p-\nabla V_s(Q)$ and drift $Q'=Q+p'$. Both preserve the canonical skew form, since the force Jacobian is symmetric. Remove the uniform position and velocity of H, leaving 22 real coordinates. The matrix $M=\operatorname{diag}(-P,P)$ with P the shift by one on the six-ring acts on both Q and p. This is symplectic and commutes with the step by invariance of the potential. Apply $M^{-1}$ after each step. Translation of the resulting fixed point to zero preserves the skew form.

For the real symplectic derivative, eigenvectors pair to zero in that form unless their eigenvalues multiply to one. Simplicity and nondegeneracy imply the real and imaginary parts of each conjugate pair span a symplectic plane. Normalize a real basis on each to unit symplectic area. In the resulting complex coordinates z (a real position plus i times the conjugate momentum per plane) the exact map is
$$
 \mathcal F(z)=Rz+B_2(z,\bar z)+B_3(z,\bar z),\qquad (Rz)_j=\lambda_j z_j.
$$
There are no higher terms because V is quartic. Let $d=11$ and let $B,C$ be the largest absolute coefficient sums in any single component, for $B_2,B_3$ respectively. Set $D_*=\max(B,\sqrt C)>0$. These are computed from the model and linear coordinates. No coefficient of the physical equations is chosen.

## 3. A positive approximate invariant to each tested order

The following finite symplectic normal-form argument uses formal series through a specified degree, without a convergence hypothesis. Write $I_j=|z_j|^2$. Suppose that through degree $m-1$ a canonical change has made the map a rotation followed by Hamiltonian maps depending only on the actions. Call that normal part L. For $m=2$ take $L=R$. After applying $L^{-1}$ the remaining factor is identity plus a homogeneous vector field of degree m and higher terms. Symplecticity at the first unmatched order makes the contraction of that vector field with the skew form a closed one-form. Integration along rays gives a homogeneous Hamiltonian of degree $m+1$.

Conjugating by the time-one map of another generator $\chi$ of degree $m+1$ changes the Hamiltonian at that order by $\chi-\chi\circ R$ up to a choice of conjugation direction. On $z^a\bar z^b$ the factor is $1-\lambda^{a-b}$. For $2\le m\le N-1$ all terms except $a=b$ can be removed by the nonresonance condition, pairing conjugate coefficients. The remaining terms depend only on the actions. Their flows preserve each action. Absorb these flows into L and proceed. This produces d formal invariants through degree N with leading terms $I_j$. An error of degree N in the transformed map first affects an action at degree $N+1$.

Pull those invariants back to the original linear coordinates and take their sum. At each even degree above two, subtract a polynomial of the formal invariants to cancel all resonant monomials at that degree without changing lower terms. The leading products of the invariants are precisely the required action monomials. The resulting polynomial
$$
 \mathcal J_N(z)=\|z\|_2^2+\sum_{n=3}^N J_n(z,\bar z)
$$
has no resonant terms above degree two, and $\mathcal J_N\circ\mathcal F-\mathcal J_N$ vanishes through degree N. This quantity measures departure from the circulating solution. It is distinct from the original site quadratic measured from zero. No equality to native Persistence is assumed.

## 4. Explicit estimate on the original polynomial dynamics

Set
$$
 d_N=\max\left(1,\max_{0<|k|_1\le N}|1-\lambda^k|^{-1}\right),\qquad
 L_N=2ND_*d_N,\qquad \rho_N=1/(2L_N).
$$
Let $a_n$ be the sum of absolute coefficients at degree n, with $a_2=d$. The degree-n invariance equation for nonresonant terms, with resonant coefficients set to zero, gives
$$
 a_n\le d_N\sum_{k=2}^{n-1} a_k[s^{n-k}](1+B s+C s^2)^k
 \le d_N\sum_{k=2}^{n-1}a_k(N D_*)^{n-k}.
$$
Indeed the majorant $1/(1-D_*s)$ gives binomial $\binom{n-1}{k-1}\le N^{n-k}$. Induction yields $a_n\le dL_N^{n-2}$ since $d_N\sum_{\ell\ge1}(2d_N)^{-\ell}\le1$.

Put $r=2\epsilon$ here only, an error radius distinct from link amplitude. Require $L_Nr\le1/(16d)$. On $\|z\|_2\le2r$ the geometric series then gives
$$
 \tfrac34\|z\|_2^2\le\mathcal J_N(z)\le\tfrac54\|z\|_2^2 .
$$
At $s=\rho_N$, $D_*s\le1/12$ and $s(1+B s+C s^2)\le(11/10)s$. The sum of absolute coefficients of the composition weighted at s is at most $d(11s/10)^2/(1-11/20)<4ds^2$. All defect terms above degree N come from that composition. For $\|z\|_2\le r$ this gives
$$
 |\mathcal J_N(\mathcal F z)-\mathcal J_N(z)|
 \le4d r^2(r/\rho_N)^{N-1}.
$$
A first exit from the r-ball stays within the 2r-ball, since $\|\mathcal F z\|_2\le r+\sqrt d(Br^2+Cr^3)<2r$ on the r-ball. For integer steps through
$$
 T_N=\left\lfloor\frac1{16d}\left(\frac{\rho_N}{r}\right)^{N-1}\right\rfloor
$$
the accumulated change up to such an exit is at most $r^2/4$. The initial value is at most $5r^2/16$. Their sum is strictly less than $3r^2/4$, contradicting exit. This is a forward bound.

For a known bound $d_N\le G N^\tau$ at all orders, take
$$
 N=\left\lfloor(64dD_*G\epsilon)^{-1/(1+\tau)}\right\rfloor
$$
when at least three. Then $L_Nr\le1/(16d)$ and $\rho_N/r\ge8d$. The stated lifetime follows with $\alpha=1/(1+\tau)$ for $\tau>11$ with the cited theorem or $\tau>131$ by the elementary proof. The safety factors above bound geometric series and one-step overshoot. None is inserted into the ER update.

## 5. Return to physical variables of the comparison

Let $C_*$ be the induced norm of the actual linear change from the Euclidean normal coordinates to maximum component error in $H/h,r/u$ on both consecutive slices. Momentum reconstructs the old slice linearly and the frame changes are signed permutations. Set $\eta=2C_*\epsilon$. Then $|H_j|/h\le2+\eta$, $|\pi_j|/h\le2+2\eta$ and $r_j/u\ge x-\eta$ throughout the interval. If $\eta<x$ the links remain positive.

The square root of $J_j=H_j^2-H_jH_j^-+(H_j^-)^2$ is a norm of two successive amplitudes. The two errors have magnitude at most $h\eta$, so their norm is at most $\sqrt3 h\eta$. By the reverse and forward triangle inequalities the original quantity obeys
$$
 3(1-\eta)^2\le J_j/h^2\le3(1+\eta)^2\quad(0\le\eta\le1)
$$
throughout the estimate. This yields controlled drift of the user's quadratic without asserting its exact conservation.

If $8\eta+2\eta^2<3$, every oriented area of neighboring chronological vectors $(H_j^-,H_j)/h$ stays negative. Its recorded value is $-3$ in units of $h^2$ and each field entry has magnitude at most two in units of h. Thus straight interpolation preserves the recorded winding by continuity. For the symmetric current $K_j(D_jH)(v_j+v_{j+1})/2$ with $v_j=(H_j^+-H_j^-)/2$, the per-bond error in units of $h^2$ is at most
$$
 \tfrac16[(2\eta+\eta^2)(3+2\eta)^2+2\eta(3+2\eta)+6\eta].
$$
This follows by bounding the three factors separately. If the bound is less than $1/2$, the negative mean current persists for every step whose neighboring slices are covered. No further ER admission or identity test follows automatically.

The [bounds checker](checks/check_bounds.py) tests the majorant arithmetic. The analytical proof is included here for independent review.
