# Two ways to reject a proposed realization without fitting coefficients

## Spatial harmonics on the round continuity base

Take frames.md with strict stability, a strictly responsive ER moment, constant background strength and the same direction-independent rate functions and weights at all addresses. Prepare the same equilibrium and compare at one common elapsed Markov parameter $u>0$. Assume linear response and use the original geometric norm on both sides. Let $g_j>0$ be the norm of the ER tensor moment change divided by the norm of the independently supplied $X=P\,\delta H/s$ for one curl harmonic $|c|=j/R$. All gains must be measured on the same system. This is an internal test of the proposed realization. The index $j$ labels spatial variation on the continuity sphere. It is not a particle spin or a measured frequency in hertz.

The derived transfer law in frames.md gives
$$
 g_j=G(u)\frac{j\mu}{\mu+j^2+1},\qquad
 \mu=\frac{m}{aK}>2,\quad G(u)=\frac{4\pi s^3}{15R}\,\chi(u)>0 .
$$
Here $\chi(u)$ denotes the sum of rate derivatives and occupancy factors in the boxed finite-time ER equation, distinct from the chirality section. Both unknown factors are common to the spatial modes. Opposite curl signs reverse the signed response. Their magnitudes must coincide at equal $j$.

**Eliminate both unknowns.** Let $Z_j=j/g_j$. The points $(j^2,Z_j)$ must lie on one increasing line $Z=A+Bj^2$ with $A/B=\mu+1>3$. In particular
$$
 \boxed{7(Z_5-Z_4)=9(Z_4-Z_3),\qquad
 1<Z_4/Z_3<19/12.}
$$
No fitted number is needed to reject a triple. In direct terms the first two readings predict $Z_5=(16Z_4-9Z_3)/7$. For three exact positive readings the equality and bound are also sufficient for the *scalar gain formula* with some $G>0,\mu>2$, since the slope and intercept are then determined with the required signs. This does not establish that any supplied source has those parameters. Every additional harmonic and every repeated time is a further test. At two times the arrays must be proportional, $g_i(u)g_j(v)=g_i(v)g_j(u)$. For a stationary preparation followed by one small step, time dependence is increasing and concave, because it is a positive sum of $1-e^{-r_e u}$. At least one term must be strict. If the rate derivatives all vanish, the measured response predicted by this channel is zero and inversion is undefined.

The check below acts directly on the polynomial test fields with the covariant derivatives, computes the quadratic operator and the curvature readout, then checks the identity. This verifies algebra on a comparison family. A native test must measure orientation, support and ER observables independently of the predicted formula. No such independent record has been claimed.

## Can the recovered lattice read both patterns with equal strength?

Here the comparison is different. Use the axial and face-diagonal directions of the 18-neighbor stencil in Science 01, aera_8820 lines 27–47. Interpret each mean wave conductance in the test as the activation fraction times the fixed base weight in (32.184). This is an additional identification. It is distinct from the squared weights in (32.358). Keep the same positive step and length factors for all bonds. Vary an incident directional load by $v^TTv$ with $T$ symmetric traceless, where $v=d/|d|$ is a *unit* direction and $d$ is a lattice displacement. Hold each spatially uniform context fixed during the wave comparison. An evolving random path is not being replaced by its mean.

Count one vector per opposite pair, three axial $e_i$ and six diagonal $e_i\pm e_j$. Write $A,D$ for the background effective weights on these classes and $a_1,d_1$ for their derivatives with respect to directional load. The local quadratic wave form comes from the small-$q$ term of $2\sum w_d(1-\cos(q\cdot d))$. The reference matrix is $(A+4D)I$. Its differential is
$$
 \delta C_{\rm lat}=\sum_d w'_d\,dd^T\,\frac{d^TTd}{|d|^2}
 =(a_1+d_1)\operatorname{diag} T
      +2d_1(T-\operatorname{diag} T).
$$
Indeed each pair of face diagonals in plane $ij$ contributes $d_1(T_{ii}+T_{jj})$ to both corresponding diagonals and $2d_1 T_{ij}$ to the off-diagonal. The axial stencil alone misses every off-diagonal input at this orientation. Both nonzero responses require $d_1\ne0$ and $a_1+d_1\ne0$. Rotation covariance requires $a_1=d_1$, since a 45-degree rotation takes a diagonal plus distortion to a cross distortion.

The quartic dispersion term has polynomial
$$
 (A+4D)\sum_i q_i^4+12D\sum_{i<j}q_i^2q_j^2 .
$$
It is isotropic exactly when $A=2D$. The temporal discretization at this order adds an isotropic multiple of $|q|^4$ and cannot change this condition. The recovered $1/3,1/6$ base weights pass the quartic test for a common positive background occupancy. With one common strictly responsive occupancy law these weights also force $a_1=2d_1$. A plus distortion then has **three halves the response** of the rotated cross distortion. Both are visible but the strength changes on rotation. The derivative and quartic tests cannot both pass with that common law on the stencil. In general the two tests would require the relative derivative $d_1/D$ to be twice $a_1/A$. No extra factor is inserted to force it.

This result compares a particular lattice to the isotropic integral in (32.365). A measured class-dependent rate, a different set of accessible displacements, or a readout retaining the continuous angular moment requires its own test. The physical wave weights and directions remain open.
