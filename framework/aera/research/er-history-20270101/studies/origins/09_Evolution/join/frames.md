# From an orientation section to a selected Helicon and an evolving ER moment

**What changed.** The earlier calculation supplied a tensor change of the connection by hand. Here the input consists of orientation changes only. The candidate persistence functional selects the connection. The ER response then follows from a rate *inequality* without choosing a rate function. Both tensor patterns can pass. These are mathematical states of a specified completion, not a derivation of a graviton or a claim that aera selects the completion.

**Domain and cost.** Use the recovered round SU(2) comparison, (32.161–168), (32.295), (32.302), (32.335–346) and (32.354–361). Take an orientation section with matrix norm as in ../persistence/chirality.md. The QMO separates the primitive chirality and orientation slots (Q 66150–66166). It does not give a map from them to this section. We test a possible carrier of (32.161), using the existing group and energy. The number and interpretation of the frames, their amplitude, smooth lift, use of minimization and applicability of the ER rates require independent verification. The analysis compares different supplied records. Inherited data are held fixed during selection and throughout any read-only R stage. The frame-only re-expression in Q 66063–66090 cannot generate the relative changes used here.

## 1. Which orientation inputs can move the tensor?

Represent supplied orientation data by $r_j U_j$ with $U_j:S^3\to SO(3)$, positive amplitudes, $M_j=2r_j^2$, $M=\sum_j M_j$ constant, and $\alpha_j=-dU_j U_j^{-1}$ in the adjoint basis. Define
$$
 H=\sum_j M_j\alpha_j/M,\quad m=bM,\quad
 K=1/R^2,\quad s=2/R,\quad A_*=\theta/2.
$$
For the variation in $A$ the candidate energy is exactly $E_H$ of stability.md. Require $H=A_*$ at the reference, $a>0$ and $m>2aK$. The last condition earns a unique smooth minimizing response near this point. There is no choice of the physical scale. For nonconstant total $M$ or a tied profile this argument would need revision.

Write $Y=\delta A$, $P$ for the orthogonal projection on symmetric, divergence-free and trace-free tensors in the coframe, and $C$ for tensor curl on that subspace. The ungauged linearized equation has self-adjoint operator $a(\mathcal L-DD^*)+m$. On TT fields $D^*Y=0$ and $\mathcal L=C^2+K$, so this subspace and its orthogonal complement decouple. Consequently
$$
 PY=\frac{m}{m+a(C^2+K)}P\,\delta H.
$$
The derivative of $*F$ is $*DY$, formally self-adjoint on a closed three-sphere, and equals $CY$ on TT fields. Since the background dual curvature is $-KI$, the TT projection of the quadrupole variation also receives contributions only from $PY$. A zero projected source is a genuine obstruction. In particular the two-frame result of ../persistence/chirality.md supplies no first-order TT source at balance. A mere gauge tangent cannot help.

## 2. An exact four-frame solution with no fitted angles or weights

Consider homogeneous flat terms from a constant frame ($\alpha_j=0$) or from
$$
 U_j(g)=O_j\operatorname{Ad}_{g^{-1}},\quad O_j\in SO(3),\qquad \alpha_j=O_j\theta .
$$
Indeed the right Maurer form of the inverse gives $-dU_j U_j^{-1}=O_j\theta$ in vector notation. Conversely a constant matrix $B$ in $\alpha=B\theta$ obeys the flatness equation $\operatorname{cof}B=B$. A singular solution must vanish by the ranks. An invertible solution satisfies $BB^T=(\det B)I$ and is a proper rotation. This exhausts the homogeneous flat factors in this frame.

Let $p$ be the fraction of the total $M$ on nonzero factors. Balance requires an average of rotations equal to $I/(2p)$. Therefore $p\ge1/2$. At $p=1/2$ all nonzero factors must be the identity by the trace bound. The tangent to a rotation there is skew and weight variations contribute only a trace. Even for general infinitesimal frame changes the other term is a derivative of a vector, orthogonal to TT after integration by parts. Indeed the difference between its ordinary derivative and the background covariant derivative is skew in the invariant frame. This step uses fixed, spatially constant reference weights.

For $p>1/2$ let $d=1/(2p)$ and use unit quaternions $(u_j,v_j)$ for the nonzero rotations. In terms of the weighted second moment $Q$ of these four-component columns, with weights on the nonzero factors normalized to sum to one, Rodrigues' formula
$$
 O=(u^2-|v|^2)I+2vv^T+2u[v]_\times
$$
forces $Q=\operatorname{diag}(1+3d,1-d,1-d,1-d)/4$. The skew part sets the mixed block to zero, the traceless part sets the spatial block to a scalar, and the two traces fix its value. Rank four requires at least four nonzero factors. This lower bound concerns homogeneous reference factors. It says nothing about a universal number of constituents.

Take the minimal case with four equivalent slots and the same amplitude in all of them, so $p=1$. The entries of $Q$ are $(5,1,1,1)/8$. For the matrix of quaternion columns divided by two, left multiplication by $Q^{-1/2}$ gives an orthogonal matrix. Unit lengths then force $u_j^2=5/8$ for every column. Choose positive lifts. The spatial unit axes have pairwise dot product $-1/3$, fixed by the orthogonality of distinct whitened columns. They are the four vertices of a regular tetrahedron up to rotation and labeling. The angle satisfies $\cos\phi=1/4$. These numbers follow from balance and equal representation weights. They were not chosen to fit a response.

One exact realization uses columns $v_j^{\rm sign}$ in the order
$$
 (1,1,1),\ (1,-1,-1),\ (-1,1,-1),\ (-1,-1,1),\qquad
 O_j=\tfrac14[I+v_j^{\rm sign}(v_j^{\rm sign})^T+\sqrt5[v_j^{\rm sign}]_\times].
$$
Their average is $I/2$. All relative frame maps $U_i^{-1}U_j$ lift to degree zero because their two factors have the same winding. Thus the degree-one two-frame restriction does not persist after adding these additional slots. On a finite block restricted to rational matrices this exact symmetric example would require checking the allowed orientations. Its full smooth rotations are a comparison assumption.

## 3. Relative frame rotations supply the entire tensor space

For smooth vector fields $\varphi_j$ change $U_j$ to $\exp(t[\varphi_j]_\times)U_j$. The flat forms vary as
$$
 \delta\alpha_j=-d\varphi_j+[\varphi_j]_\times O_j\theta .
$$
On relative variations $\sum_j\varphi_j=0$ the derivative terms cancel exactly. The coefficient of $\theta$ in $\delta H$ is
$$
 X=\tfrac14\sum_{j=1}^3[\varphi_j]_\times(O_j-O_4).
$$
This map is square. In row-major output order and input order $(\varphi_1,\varphi_2,\varphi_3)$ its determinant for the displayed labeling is $-\sqrt5/16384$, evaluated in check_frames.py by exact elimination. Thus the map is onto, point by point, with a constant inverse. Every smooth TT test direction occurs in the range. No desired screen rotation or gravitational coupling is used to define the map. This is a rank calculation. Choosing a preimage by inversion would not explain why a physical History excites it.

For $X$ itself TT, $\delta H=sX$ and $\delta A$ is TT. Using the previous atlas calculation or directly differentiating the spherical moment at $*F_*=-KI$ gives
$$
 \boxed{\delta M_2=\frac{4\pi}{15}s^3 C
               \frac{m}{m+a(C^2+K)}X,\qquad \delta M_0=0.}
$$
On curl eigenvalues $c=\pm j/R$, $j=3,4,\ldots$, the gain is nonzero with opposite signs and equal magnitudes for the two signs. The response decays as $1/|c|$ at high spatial frequency. The inverse therefore costs a derivative. No uniform high-frequency isometry or flat-limit normalization follows. On the lowest left-invariant tensors, $c=-3/R$ and the dimensionless fraction is $m/(m+10aK)$, strictly between $1/6$ and $1$ above threshold. The connection has dimension inverse base length, $m/a$ has inverse base length squared and $M_2$ has inverse base length to the fourth power. No physical time or length is assigned.

A simple direct test, requiring no inverse, tilts just one tetrahedral axis at fixed angle. With unit axis $n$ and $\delta n\perp n$, the symmetric change of the mean coefficient is $(3/16)(\delta n\,n^T+n\,\delta n^T)$. The remaining skew term is a constant gauge tangent of the connection and makes no first-order contribution to the load. Both independent tilts have the same gain. On a screen with unit normal neither perpendicular nor parallel to $n$, the projection of $n$ is nonzero and projection of $n^\perp$ to the screen is invertible. On that plane, taking the traceless part of the symmetric product with a fixed nonzero vector is invertible as a map from vectors to the two shape components. Thus this one relative axis already supplies rank two on such a screen. These spatial tensors have no derived propagation frequency.

## 4. Through the ER update, without guessing rates

At a fixed address, work with the two-state incidence law (32.354–361), finite eligible pairs, fixed weights $w_e$, all other inputs fixed, rates $\alpha_e(L),\beta_e(L)>0$ depending on direction only through the curvature load, and common isotropic reference $L_0=2K^2$. Assume differentiability, $\alpha'_e\ge0$, $\beta'_e\le0$. Let $r_e=\alpha_e+\beta_e$ in this paragraph only. Initialize at the equilibrium for $L_0$ and change the context to the nearby supplied minimum. At elapsed Markov parameter $u$,
$$
 p_e(u,L)=p_{\infty,e}(L)+(p_{\infty,e}(L_0)-p_{\infty,e}(L))e^{-r_e(L)u},\qquad p_{\infty,e}=\alpha_e/r_e .
$$
Differentiating and integrating the traceless spherical moment of $\sum w_e^2 p_e$ gives
$$
 \boxed{\delta D_{2,\mathrm{ER}}(u)=
 \left[\sum_e w_e^2(1-e^{-r_e u})
 \frac{\beta_e\alpha'_e-\alpha_e\beta'_e}{r_e^2}\right]_{L_0}
 \delta M_2 .}
$$
The limit at zero is zero, the initial slope is obtained by replacing the parentheses by $r_e$, and the limit at infinity is the prior stationary gain. For any $u>0$ a strictly responsive weighted pair suffices for both components. Independence among pairs is unnecessary for this mean. Constant rates pass weak monotonicity and erase the response, so a positive gain cannot be inferred without the strict test. This is an initial-value calculation across contexts, with no assumption of a physical instantaneous quench of protected data.

There is also an exact finite-amplitude statement. In an orthonormal eigenbasis of $B^TB$ for $B=*F$, $L(v)=\operatorname{tr}(B^TB)-v^TB^TBv$. Each $p_e(u,L)$ is nondecreasing by comparing the scalar differential equations at equal probability. If some weighted pair gives strict increase across the observed range, the resulting directional function $\Phi(L)=\sum w_e^2p_e(u,L)$ is strictly increasing. Reflections make its traceless moment diagonal. Subtract eigenreadings $i,j$ and interchange $v_i,v_j$ in half the integral. The result is
$$
 \tfrac12\int(v_i^2-v_j^2)[\Phi(L(v))-\Phi(L(v^{ij}))]\,d\Omega .
$$
It has the opposite sign to the difference of the corresponding Gram eigenvalues and vanishes exactly at degeneracy. Thus the ordered principal directions of the Helicon load survive, even if the rates are unknown. Repeated eigenspaces carry no distinguished axis. The result stops at an ER statistic. Neither a particular joint sample path nor the metric correction in (32.366) follows.

**Background for the quaternion representation.** See [Saunderson, Parrilo and Willsky, Semidefinite descriptions of the convex hull of rotation matrices](https://arxiv.org/abs/1403.4914). All rotation and rank identities used here are derived or tested above.
