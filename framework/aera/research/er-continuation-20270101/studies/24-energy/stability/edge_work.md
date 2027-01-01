# Indefinite circulation with bounded signed work on each bridge

**Result.** On each sufficiently close, smooth Diophantine D2 torus specified below, signed work accumulated by **every fixed bridge** stays bounded. The sum of the magnitudes of those same exchanges grows linearly. So does directed wave transport around the ring, with a common nonzero signed mean. These three conclusions concern one uninterrupted trajectory. The exactly repeating reference itself has zero graph work.

## 1. Scope and convention

Use MK-ULTRA at b64366b63976aba49dfb657ad3d87b3bd4ddfe14, ER–Time Shell integration REPORT.md §7.1, lines 236–265, and the extension of the fixed-weight r19 Gravity (2.7) used in aera_ER_Return.zip, cycle/forecast.md §2. GR QMO canonical lines 63307–63319 mark the local D2 development as exploratory. Take the homogeneous unforced six-cycle with the uniform field and drift removed. Write $X=H/h$, $R=r/u$, $K=c_A^2r^2=R^2/3$, $g_e=X_i-X_j$ on edge $e=(i,j)$ and $v=(X^+-X^-)/2$. Use units of $h^2$. Superscript plus and minus denote neighboring time cuts.

For the symmetric endpoint split the full contribution of edge e to the wave energy change, the directed current, and the outgoing site energy satisfy
$$
 W_e[n]=\tfrac12(K_e-K_e^-)g_e^- g_e,\qquad
 J_{i\to j}[n]=\tfrac12 K_e g_e(v_i+v_j),\qquad
 E_i[n]-E_i[n-1]+\sum_j J_{i\to j}[n]=\tfrac12\sum_{e\ni i}W_e[n].
$$
Here $E_i[n]=\tfrac12(X_i^+-X_i)^2+\tfrac14\sum_{e\ni i}K_e g_e g_e^+$. Positive W means a gain on the wave side of this particular balance. Reversing the spatial edge reverses J but leaves W fixed. Reversing the two time slices in the work expression reverses W. On the exact reference, a change of K always touches a vanishing gap.

The assumption for this result is an invariant compact Lagrangian torus of the moving-frame two-slice map, with smooth angle embedding and translation $\theta\mapsto\theta+\omega$ on the eleven-dimensional torus of period $2\pi$. Use the family studied in aera_ER_Return.zip, stability/stability.md §§1–5. Require
$$
 |1-\exp(i k\cdot\omega)|\ge\gamma |k|^{-\tau}\qquad(0\ne k\in\mathbb Z^{11})
$$
for some positive bound $\gamma$ and finite $\tau$, with Fourier decay sufficient for absolute summability after multiplication by $|k|^\tau$. Smooth or analytic embeddings suffice. The constants are properties of that orbit. They do not enter the dynamics. The proof below is conditional on this torus hypothesis and does not require selecting a numerical parameter pair.

## 2. Why all six edges have the same mean

Orient e from j to j+1. Set $\ell=j-n\pmod6$. In the moving frame the edge magnitudes are shifted by n, and the fields are shifted and multiplied by $(-1)^n$. Thus
$$
 K_j[n]=\widetilde K_\ell(\theta),\quad
 g_j[n]=(-1)^n\widetilde g_\ell(\theta),\quad
 g_j[n-1]=-(-1)^n\widetilde g_{\ell+1}(\theta-\omega).
$$
The sign cancels from the two-gap product and from the product of gap with centered velocity. Each fixed edge reads the **same** two functions $W(\theta,\ell),J(\theta,\ell)$ along
$$T(\theta,\ell)=(\theta+\omega,\ell-1).$$
Each nonconstant Fourier mode $\exp(i k\cdot\theta+2\pi i m\ell/6)$ has multiplier $\lambda=\exp(i k\cdot\omega-2\pi i m/6)\ne1$. The time average vanishes by geometric summation. Uniform approximation by trigonometric polynomials extends the mean identity to continuous functions. Every initial phase therefore yields the same average, denoted by angle brackets. Equivalently every sixth iterate is dense at its fixed cyclic index.

Summing site balances cancels all currents. The total wave energy stays bounded by compactness, so the time average of the **sum** of the edge works is zero. Equal edge means now give $\langle W\rangle=0$ separately for every address. The near-reference spatial mean of J remains strictly negative by continuity, since on the reference it is $-1/2$. Consequently $\langle J\rangle<0$.

Work is not identically zero on any sufficiently close full-dimensional torus. Consider a phase where a given bridge enters its weak position. Its weight difference and its preceding gap are bounded away from zero for a sufficiently close torus at fixed $0<x<1$. The present gap cannot vanish identically there. Otherwise its differential annihilates every tangent vector. Its Hamiltonian vector then lies in the symplectic orthogonal of the tangent space, which equals that tangent space by the Lagrangian property. It is a nonzero constant momentum translation in the mean-free phase space. Its complete straight line cannot lie in a compact torus. Therefore $\langle |W|\rangle>0$. Continuity and zero signed mean imply both signs recur on each edge, with each sign attaining a magnitude bounded away from zero along some subsequence. The bound depends on the torus.

## 3. Bounded cumulative change, even at a single address

For either smooth observable $f=W$ or $J$, expand $f-\langle f\rangle$ in the above modes. For $k\ne0$ the geometric factorization of $1-\lambda^6$ gives
$$
 |1-\lambda|\ge |1-\exp(6i k\cdot\omega)|/6
 \ge \gamma 6^{-1-\tau}|k|^{-\tau}.
$$
For $k=0$, $m=1,\ldots,5$, the denominator is at least one. Dividing each nonconstant Fourier coefficient by $1-\lambda$ thus produces an absolutely convergent series for a bounded real function B with zero mean and
$$
 f-\langle f\rangle=B-B\circ T .
$$
The function is unique up to an additive constant among continuous solutions because T has dense forward orbits. This calculation is a bound on the dynamics already present. It does not add a response law. For an arbitrary start time and N consecutive cuts, taking the reference edge direction gives
$$
 \left|\sum W_e\right|\le 2\|B_W\|_\infty,\qquad
 \sum |W_e|=N\langle |W|\rangle+o(N),\qquad
 \left|\sum J_e-N\langle J\rangle\right|\le2\|B_J\|_\infty .
$$
Cumulative positive work and the magnitude of cumulative negative work each have asymptotic slope $\langle |W|\rangle/2$. Absolute values need only the continuous mean argument. The same work result applies to the individual edges of this translating pattern. It need not apply to an arbitrary bounded trajectory whose different edges have different mean work. There is no claim of a uniform bound across all tori. Without the smooth Diophantine assumption the argument for zero mean alone gives only sublinear cumulative signed work.

## 4. What an ordered History could retain

Anchor relative balances $b_e[0]=0$ at the chosen initial cut. Then
$$
 b_e[n+1]=b_e[n]-W_e[n],\qquad
 C_i[n]=E_i[n]+\tfrac12\sum_{e\ni i}b_e[n+1]
$$
satisfy $C_i[n]-C_i[n-1]+\sum_j J_{i\to j}[n]=0$ exactly. This bookkeeping holds on every trajectory. On these tori each relative balance is bounded since it equals the change of $B_W$ from the anchor. The update uses only the two slices ending at n, provided both weights and both gaps are already available. The factor one half follows from the chosen symmetric split. The initial zero sets the origin for changes. It has no implication for absolute physical energy.

This does not make b a nonnegative mechanical storage, nor does it identify C with native continuity. Its value depends on the observable and the anchor. Fourier inversion proves existence. The actual summation uses only successive observations. For a fixed base, a bounded monotone response solely to accumulated absolute work must converge, even sampled every six cuts. It cannot reproduce the nonconstant recurrent strength on a full torus. Indeed the position-gradient argument above applied to $R_e$ shows it is nonconstant, and it is positive here. A cumulative signed record can recur, but native access to it and evaluation of the rates still require evidence.

**Why an instantaneous potential on positions alone fails.** Suppose at one phase the full edge work were $F(z^-)-G(z)$ on a measurable positive-volume set of two-slice data. Allow all current positions $z=(X,R)$ and all previous positions $z^-$, even with distinct functions at different phases. The two positions are independent coordinates on mean-free phase space. By integrating over pairs of current states with a common predecessor, a positive-measure set of such pairs must have a positive-measure set of common predecessors. To see this, first restrict to a bounded product box of positive intersection. Integrate the square of the current-section volume over predecessors and use Fubini. Choose a pair with $g_1\ne g_2$, since equality is a null hyperplane. The work difference must be constant over their common predecessors. Yet it equals
$$
 \tfrac12 g^-\big[K_1g_1-K_2g_2-K^-(g_1-g_2)\big] .
$$
This is a nonconstant polynomial in the independent previous edge amplitude and field gap. No level set has positive volume, a contradiction. Equivalently a universal smooth one-slice potential would already fail the mixed-derivative test. The argument concerns a positive-volume family. It leaves open lower-dimensional constraints, a two-slice state, or a path-dependent account.

[Offline checks](check_edge_work.py) verify the balance, rotation, Fourier factors and potential obstruction. The analytic steps above supply the long-time result. No finite replay certifies general indefinite stability or native link activation.
