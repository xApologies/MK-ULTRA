# Which part of the memory survives changing the fractions?

**Claim.** In the matched three-cell comparison, R4 distinguishes the histories after every finite number of common cycles in exact arithmetic. The difference tends to zero. Both statements hold for every fixed choice of the five blend fractions strictly between zero and one, subject to the specified geometry, normalizations and writes. The limiting rate depends on the choices. The number $81/100$ has no universal status.

## 1. What is being varied

Use the reconstructed H2 runner lines 370–533 and the input mapping from the earlier pre-resolution checkpoint. Compare two ordered prefixes of two interleaved chains $(1,0,5)$ and $(4,3,2)$. At the second mark, $(4,1)$ gives endpoint pairs $(5,5)$ and $(5,5)$ on contacts $(1,2)$ and $(4,5)$. The other prefix $(4,3)$ gives $(8,8)$ and $(5,5)$. Denote these cases by L and H. They agree on all six loads after the third action. A closed bookkeeping slot gives a zero reference for normalization. Both exposed slots have unit shell surface, environmental admissibility, pair source, closure, vacancy and resistance, with equal chirality. The unequal continuity sums here are supplied inputs. They do not represent a measured physical bridge.

R2 sums the two directed gross transfers, which have a common positive factor on the exposed slots. Normalize by the maximum, denoting this operation by N. The profiles are $E_L=(1,1)$ and $E_H=(1,t)$, with $t=10/16=5/8$. This ratio follows from the saved stocks. It does not follow from choosing a memory fraction. The subsequent matched input is supplied once, giving $E=(1,10/13)$ on both histories. It stays constant because within each cell the two directions transfer equal and opposite net amounts. R1 reads unchanged surface inputs. Use the exact equations where the normalizer has nonzero range. For code comparisons the range must also clear its numerical cutoff. The measurements here span the comparison slots, so this operation is not a point-local law.

Write $m,c$ for the incoming adjacency and corridor arrays. The notation below leaves **existing** fractions unspecified, for a sensitivity proof only. Let $a$ be the fraction of new exchange in R2, $b$ the fraction of surface in R3, $\ell$ the fraction of normalized memory in R4, $f$ the fraction of an accepted candidate imprinted on the corridor and $d$ the fraction retained in R7. Quantify over $0<a,b,\ell,f,d<1$. No value is selected for physics. The equations on the exposed slots, with $\mathbf1=(1,1)$, are

$$
 A=(1-a)m+aE,\qquad B=(1-b)c+b\mathbf1,\qquad
 K=(1-\ell)\mathbf1+\ell N(A+B),
$$
$$
 m'=dA,\qquad c'=d[(1-f)B+fK].
$$

The first component of every K is one and the second is positive and at most one. Thus the candidate normalization in the write leaves K unchanged. The [R5 proof](../selection/selection.md) gives positive selection and survival on both branches for this entire range. Starting at zero, all these arrays preserve the property that the first entry is maximal and the closed third entry is zero. Memory enters R4 before R5. The first R4 comparison uses no R7 relaxation.

## 2. The strict difference

At the distinguishing prefix, the second component of $K_L-K_H$ is

$$
 \Delta K_{\rm initial}=\ell\,\frac{a}{a+b}(1-t)>0.
$$

The first component is unchanged. The differing contact is the second one since normalization divides by the first. At entry to the first matched cycle, define $D_0=m_{L,2}-m_{H,2}=da(1-t)>0$ and $J_0=c_{L,2}-c_{H,2}=df\Delta K_{\rm initial}>0$. The common first entries of the pre-decision arrays A and B on matched cycle k are $A_k,B_k$, with $Z_k=A_k+B_k$. At the second slot the R4 and returned memory differences obey

$$
 \delta_k=\ell\,\frac{(1-a)D_k+(1-b)J_k}{Z_k},
 \qquad D_{k+1}=pD_k,\qquad
 J_{k+1}=d[(1-f)(1-b)J_k+f\delta_k],
 \qquad p=d(1-a).
$$

Every displayed difference is strictly positive by induction. An arbitrarily small positive difference need not be resolvable at finite precision. There is no positive lower bound uniform in the fractions. Resetting both memories makes identical subsequent inputs give identical outputs. A vanishing write, vanishing read or complete erasure can invalidate this conclusion.

## 3. Proving decay without inserting a rate

Let $h=d(1-f)(1-b)$ and $j=df(1-b)$. The maxima satisfy

$$
 A_{k+1}=p A_k+a,\qquad B_{k+1}=h B_k+b+j .
$$

Starting with the distinguishing pass, the first-slot values are simply iterates from zero of the same two increasing affine maps. Therefore $Z_k$ increases to $Z_*=a/(1-p)+(b+j)/(1-h)>0$. Write

$$
 J_{k+1}=u_kJ_k+v_kD_k,\qquad
 u_k=h+\ell j/Z_k,\qquad v_k=df\ell(1-a)/Z_k .
$$

Both coefficients approach positive limits u and v. Since $Z_*>(b+j)/(1-h)$,

$$
 u=h+\ell j/Z_* < h+(1-h)\ell j/(b+j)<1.
$$

Thus the corridor difference is eventually bounded by a contraction plus a vanishing geometric input. Both its value and the R4 difference tend to zero. This proof allows transient changes in the rate.

**Sharper limit.** Set $r_k=J_k/D_k$. If $p>u$, then $r_{k+1}=(u_k r_k+v_k)/p$ is eventually contractive with converging coefficients. Subtract $v/(p-u)$ to get a contraction plus an error tending to zero, so $r_k$ converges to that positive value. If $p\le u$, then $u_k\ge u$ and $v_k\ge v>0$. The ratio grows without bound, including at equality. In the latter case $J_{k+1}/J_k=u_k+v_k/r_k\to u$. Substituting into the expression for $\delta_k$ in either case gives

$$
 \lim_{k\to\infty}\frac{\delta_{k+1}}{\delta_k}=\max(p,u)<1.
$$

At the archived settings p dominates, recovering the earlier $81/100$ limit only for that control. In general the corridor can be slower. For example as $a$ tends to one with the other fractions fixed, p tends to zero while $u\ge h>0$. No general rate follows from the qualitative persistence of memory.

**Boundary.** This is a theorem about the exact matched reconstruction, conditional on the input mapping, repeated R passes and convex updates. It does not derive those updates as a native rule, predict a physical lifetime, or establish nonlinear stability for D2. [Symbolic checks](check_retention.py) verify the identities. The convergence argument is given above.
