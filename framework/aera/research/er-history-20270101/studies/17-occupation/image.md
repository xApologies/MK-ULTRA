# What actually occupies the crossing plane?

## 1. An exact overlap calculation

The only new inputs here are maps formed from the [site record](input/joint_history.csv) and [occurrence record](input/strand_history.csv). In equal counting let F have a row for each moving triple, with ones in its three participating columns. Let $K=\ker F$ and $P_K$ be the orthogonal projector onto K. At step n let $B_n$ be the matrix that sums the occurrence entries present at each of six sites. Its columns are site unit vectors. The [checker](checks/check_image.py) computes K directly by rational elimination on F. Its columns are indexed by persistent occurrence identity. The prior record supplies that identification. Anonymous totals do not.

There are two very different constructions.

- A local **copy** of a site reading passes $Y_j$ to every occurrence present there. This is $B_n^T Y$.
- An **inverse on K** asks which contrast vector in K would sum to a specified site pattern. It can use all linked records, including the information about which occurrences cross together.

The first operation is local. The second is a reconstruction, which by itself is not a generator.

Let $V=\{(a,b,c,a,b,c):a+b+c=0\}$ and $P_V$ be its counting projector. With $t=\lfloor i/2\rfloor\bmod3$, the reconstructed kernel is $z_i=u_t$ with $\sum_t u_t=0$. The number at site j in class t is $2-{\bf1}_{j+t=2\bmod3}+{\bf1}_{j-n=1\bmod3}$. Hence
$$
 (B_nz)_j=-u_{2-j},\quad
 \|z\|^2=12\sum_t u_t^2,\quad
 \|B_nz\|^2=2\sum_t u_t^2 .
$$
In particular the restriction of B to K is independent of time. The map $\sqrt6 B_n|_K$ is an isometry onto V. Equivalently
$$
 6P_K B_n^T B_n P_K=P_K,\qquad 6B_nP_KB_n^T=P_V .
$$
The inverse of the unscaled sum on V is exactly $Y\mapsto6P_KB_n^T Y$. No energetic calibration is inferred from that counting identity.

For the saved wave $H_n=hq_n$, $q_j(n)=(-1)^n(2,-1,-1)_{j-n\bmod3}$, the unique inverse is
$$
 z_i(n)=-H_{2-t}(n)=-h(-1)^n(3{\bf1}_{r_i(n)=2}-1),\qquad r_i(n)=t+n\bmod3.
$$
It requires a reading of live class and wave parity. The formula explains why the angular plane of the linked transfers can be reconstructed from this wave. For passive values frozen on the occurrences, $B_nz$ would be static. This time-dependent inverse alone does not update an occurrence's state by an admitted physical rule.

## 2. Can a shared local wave value already be that inverse?

For a direct copy $c=B_n^T H_n$, $\|c\|^2=66h^2$ from the populations 5, 8 and 5 repeated twice. The squared projection into K is $\|P_K c\|^2=\|H_n\|^2/6=2h^2$. Consequently
$$
 \frac{\|P_K c\|^2}{\|c\|^2}=\frac{1}{33}.
$$
This measures vector overlap under this copying convention. It is **not** a fraction of gravitational energy, a probability or a physical population. For any site-constant lift the projector onto its six-dimensional space is $P_{\rm site}=B_n^T(B_nB_n^T)^{-1}B_n$. On K the squared principal cosines are $1/40$ and $1/30$. To see this, the Rayleigh quotient is one sixth of the weighted mean of $1/N_j$ under squared site amplitude on V. The residue of population eight can carry between zero and $2/3$ of that power since the three coordinates sum to zero. Both endpoints occur. Therefore no nonzero site-constant copy lies exactly in K. An independent occurrence reading or an actual history-dependent transformation is required to put it there.

## 3. A signed second direction exists at each slice

The r19 (2.5) discrete action gives momentum $\pi_n=H_n-H_{n-1}$. Counting inner products on the six sites give
$$
 [H_n,\pi_n]^T[H_n,\pi_n]=h^2\begin{pmatrix}12&6\\6&12\end{pmatrix}.
$$
Thus the two lifted columns span K on **each** cut. Orthogonalization to the same length gives
$$
 W_n=(2\pi_n-H_n)/\sqrt3=(H_n-2H_{n-1})/\sqrt3.
$$
The two-column matrix $[H_n,W_n]$ is multiplied on the right by a rotation through $\pi/3$ each update. In particular $H_{n+1}=(H_n+\sqrt3W_n)/2$. A wave and its momentum can therefore give an exact plane with nonzero oriented area, even for one prescribed scalar solution. Changing the initial wave phase is a distinct question from varying two transverse amplitudes independently at one phase.

## 4. A decisive propagation test

Take the same graph force as r19 (1.46–53), (2.2–7) and QMO 53610–53683, on the supplied varying positive strengths of the D2 comparison. Set $L_n=D^T\operatorname{diag}(1,x^2,1,1,x^2,1)D/3$ at n zero, with the diagonal shifted n sites thereafter. Here $D_jH=H_j-H_{j+1}$, and $0<x<1$ is the inherited weak-to-strong amplitude ratio. Both H and W have second time difference equal to their negative. Directly,
$$
 L_nH_n=H_n,\qquad L_nW_n=\frac{1+2x^2}{3}W_n,\qquad
 (\Delta^2+L_n)W_n=-\frac23(1-x^2)W_n .
$$
In particular an arbitrary fixed linear combination of the two histories solves the same wave equation only if its W coefficient is zero. Another signature is that H has zero difference across each weak edge, while W has squared difference $12h^2$. A positive mean of independent squared gaps would change that bridge. The limit $x=1$ removes the force splitting but also removes the saved strength contrast. For finite source parameters the D2 orbit condition gives zero amplitude there. No parameter was changed to induce degeneracy.

The [full periodic calculation](rotation.md) rules out a second independent 18-step scalar wave in V without restricting it to those two explicit histories. The [coupled test](coupled.md) then checks allowing the bridges themselves to vary. These conclusions distinguish an exact identification as a **spatial harmonic** from the independent internal tensor degrees of freedom required by r19 (1.81–87) and (1.278–280).
