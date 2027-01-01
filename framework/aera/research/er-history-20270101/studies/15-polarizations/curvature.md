# What Helicon curvature can carry

**Local result.** The connection candidate in r19 admits two independent angular changes at fixed scalar load under a precise rank condition. Both can coexist with unchanged transport on a finite set of corridors. Holding enough infinitesimal loop data fixed can remove one or both. The screened one-amplitude subfamily has a further restriction. These statements concern the angular information at a point. Which changes belong to the gravitational sector of one ER History remains a separate dynamical question.

## 1. Read the two angular coefficients from the existing load

Use the candidate in r19 (32.335–342) on an oriented three-dimensional tangent space with a fixed reference metric. The test algebra is the three-dimensional $\mathfrak{su}(2)$ of §32.213 with its given positive invariant inner product. The broad calculation allows smooth variations of this connection. The screened family is examined separately below. No identification of this test algebra with the physical gauge group is assumed.

Let $F=dA+A\wedge A$ and write $B=\star F$ as a matrix whose columns are the internal vectors $B(e_i)$ in an orthonormal spatial basis. The Gram matrix $Q=B^{\mathsf T}B$ is invariant under internal changes of orthonormal frame. At a unit direction $v$ the load and its moments are

$$
 L(v)=\|i_v F\|^2=\operatorname{tr}Q-v^{\mathsf T}Qv,\qquad
 M_0=\frac{8\pi}{3}\operatorname{tr}Q,\qquad
 M_2=-\frac{8\pi}{15}\left(Q-\frac{\operatorname{tr}Q}{3}I\right).
$$

To obtain these formulas apply (32.342–346) separately to the real components of the actual curvature and sum in an internal orthonormal basis. The bracket remains in the curvature. Projection of the connection onto a single scalar one-form would generally discard that bracket. The factors follow from the stated sphere area $4\pi$ and the unit-sphere fourth moment $4\pi(\delta_{ij}\delta_{kl}+\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk})/15$. The latter follows by rotational symmetry and double contraction.

Use a supplied unit normal $n=e_3$ and screen $n^\perp$. On $v=(\cos\phi,\sin\phi,0)$, the coefficients of $\cos(2\phi)$ and $\sin(2\phi)$ are

$$
 c=\frac{Q_{22}-Q_{11}}{2},\qquad s=-Q_{12}.
$$

The remaining part is constant on this circle. Under the passive basis turn of r19 (1.130–131), $c+is$ acquires the factor $e^{-2i\psi}$. The quadratic directional load gives the full angular law in this tangent space. Identifying the angle with the physical transverse angle requires a correspondence of frames.

## 2. Exactly when both pure tensor directions exist

Keep $M_0$ fixed and require the **entire** change of $M_2$ to be a real, transverse and traceless (TT) tensor

$$
 T=\begin{pmatrix}u&v&0\\v&-u&0\\0&0&0\end{pmatrix},
 \qquad Q'=Q+H,\qquad H=-\frac{15}{8\pi}T .
$$

Here $u,v$ specify the desired angular response. The moment equations force this Gram change uniquely. Its directional load difference on the screen is $15[u\cos(2\phi)+v\sin(2\phi)]/(8\pi)$. It vanishes in direction $n$.

**Claim.** With unrestricted local connection variations, a full neighborhood of zero in this two-dimensional plane can be realized at fixed $M_0$ exactly when $\ker B\subseteq\operatorname{span}(n)$. This allows rank three or rank two with the unique null direction along propagation.

**Proof.** If a null vector has nonzero screen projection, a TT form can be positive on that vector. Even an arbitrarily small positive multiple would force a negative value of $Q'$ there. Conversely, work on $V=(\ker B)^\perp$. Under the stated condition $H$ annihilates the kernel and $Q$ is positive definite on $V$. A sufficient size bound is $\|H\|_{\rm op}<\lambda_{\min}(Q|_V)$. The exact test for any one target without extra data is $Q'\succeq0$, since a three-dimensional positive semidefinite Gram matrix admits a three-row factor. For small targets on $V$ take the positive square root

$$
 B'=B Q^{-1/2}\left(Q^{-1/2}Q'Q^{-1/2}\right)^{1/2} Q^{1/2}.
$$

All matrix powers here act on $V$, extending $B'$ by zero on the original kernel. Multiplication gives $B'^{\mathsf T}B'=Q'$ and $B'=B$ at $T=0$. In the full-rank case $Q^{1/2}n$ is an eigenvector of eigenvalue one of the middle positive matrix, so $B'n=Bn$. This holds trivially in the rank-two case. The derivative at full rank is $\delta B=-15 B^{-\mathsf T}T/(16\pi)$, obtained by differentiating the square root at the identity. In either case the two independent data survive in the exact moments. Internal gauge transformations cannot produce these changes since they preserve $Q$.

This is a lift at a point. Section 4 constructs actual smooth connections with those prescribed curvature values. The lift makes no claim of unique connections or of a field law between the samples.

## 3. What the narrower screened family loses

On the round branch (32.348, 32.351–353) the source gives $A=k\theta$, $k=k_0+\alpha\eta$ and $F=dk\wedge\theta+k(k-1)\theta\wedge\theta$. In the frames of §32.301, with $g=\nabla k$, write $B=aI+t[g]_\times$, where $[g]_\times x=g\times x$. The scalar $a$ is the dual bracket factor proportional to $k(k-1)$ and $t$ is the signed nonzero scale of the Maurer–Cartan form in these frames. Both are determined by the chosen source geometry and normalization. Neither is fitted. Then

$$
 Q=(a^2+t^2|g|^2)I-t^2gg^{\mathsf T},\qquad
 \det B=a(a^2+t^2|g|^2),\qquad
 M_2=\frac{8\pi t^2}{15}\left(gg^{\mathsf T}-|g|^2 I/3\right).
$$

A background with $k(k-1)\ne0$ therefore meets the full-rank condition of §2. The variations constructed there generally leave the family $A=k\theta$.

**After screen projection.** The complex angular coefficient of the load is $t^2(g_1+i g_2)^2/2$. The real Jacobian determinant with respect to the transverse gradient components is $t^4(g_1^2+g_2^2)$. An oblique gradient can exhibit both responses even at fixed $M_0$ within a family of static source packets. Indeed, actively rotate the anchor configuration about the observation point in round $S^3$, keeping the reference screen fixed. Rotation invariance and uniqueness of the positive-screening equation in (32.348) rotate $g$ by the corresponding spatial rotation and preserve $k$ and $|g|$ at that point. The tangent to the rotation orbit spans $g^\perp$ for nonzero $g$. Its projection onto $n^\perp$ has rank two when $n\cdot g\ne0$. Combined with the Jacobian above, this requires both a nonzero transverse component and a nonzero normal component. This compares different anchor data. With fixed positive screening, fixed metric and identical sources the elliptic solution is unique.

**Before projection.** Rotate the screen axes so $g=(r,0,b)$ and write $\delta g=(u,v,w)$. For the full $\delta M_2$ to be transverse one must have

$$
 rw+bu=0,\qquad bv=0,\qquad 2bw-ru=0 .
$$

If $b\ne0$ all three variations vanish. For $b=0$ and $r\ne0$ only $v$ survives. At $g=0$ the differential vanishes. Thus this family alone cannot provide two *already transverse* linear moment responses. This is a restriction on the unprojected moment at fixed geometry. It leaves open the independent tensor generation and projection in r19 (1.278–279).

## 4. Smooth connections and transport on the same corridors

For a desired curvature difference $\Delta F=\star (B'-B)$ at a point with centered coordinates $x^i$, define the local change in the connection by

$$
 (\Delta A)_j(x)=\tfrac12 x^i\Delta F_{ij}(0)
$$

near the origin and multiply by a smooth cutoff equal to one there. This is an existence proof with no physical length scale assigned. At the origin $\Delta A=0$, the bracket change vanishes, and the antisymmetric derivative equals $\Delta F$. Thus the lift is exact even for finite changes, and the curvature is that of an actual connection. In particular it satisfies its own Bianchi identity.

If finitely many vertices have disjoint such neighborhoods and all incident paths are radial there, the change contracts to zero with every path tangent by antisymmetry. Choose the supports to miss all other paths. The path equation in (32.269) is unchanged along every selected edge, including reversals and concatenations. All corresponding products and loop returns in (32.271) agree. This includes graphs with geodesic edges in normal coordinates near each vertex under the stated separation hypotheses. A shared vertex has just one prescribed curvature per background slice.

A smooth embedded corridor admits a related construction. In tubular coordinates $(s,y^1,y^2)$ set, for transverse indices $a,b$,

$$
 (\Delta A)_s=y^a\Delta F_{as}(s),\qquad
 (\Delta A)_b=\tfrac12 y^a\Delta F_{ab}(s)
$$

with a cutoff equal to one along the curve. Along $y=0$ the entire connection change vanishes and its exterior derivative is the prescribed curvature difference. Closed paths require the data to agree in the return frame. This realizes a prescribed profile while preserving transport along that curve. It does not derive its evolution.

**Optional scalar History condition.** The finite corridor construction need not preserve the Chern–Simons functional (32.263) automatically. Within smooth unrestricted test connections it can also preserve that single value locally. Assume there is a ball away from the selected corridors with $F\ne0$ and the chosen invariant trace is definite up to sign on $\mathfrak{su}(2)$. Take a nonnegative smooth bump $\chi$ supported there, positive where the curvature is nonzero, and $a_{\chi}=\chi\,\star F$ with the star denoting the Hodge dual. On closed $S^3$ cyclicity and integration by parts give

$$
 D\mathrm{CS}_A[a_{\chi}]=\frac{1}{4\pi^2}\int\operatorname{tr}(a_{\chi}\wedge F)\ne0 .
$$

The derivative follows by varying the quadratic and cubic terms in (32.263). The discarded differential is $-d\operatorname{tr}(A\wedge a_{\chi})/(8\pi^2)$. The implicit function theorem determines a unique small coefficient of $a_{\chi}$ near zero, for that chosen witness direction, restoring the original local representative after small smooth finite-dimensional vertex variations. It leaves the selected transports and vertex moments unchanged. This mathematical freedom does not select a physical compensating mechanism. Equality of one History functional and selected paths is weaker than equality of a complete native History.

## 5. What additional loop memory would fix

Suppose the background retains the leading infinitesimal loop transports of (32.273) in one common frame with a faithful Lie-algebra representation. If their oriented area normals span $N$, the retained data fix $B|_N$. For full-rank $B$ and small pure TT changes at fixed scalar load this is possible exactly when

$$
 T(x,y)=0\quad\text{for all } x,y\in N .
$$

Necessity follows by comparing Gram matrices on $N$. For sufficiency use a basis starting in $N$. The leading block of $Q'$ then agrees with that of $Q$. Their upper triangular Cholesky factors $R',R$ with positive diagonal agree on the first $\dim N$ columns. Write $B=OR$ with $O$ orthogonal. Then $B'=OR'$ realizes the target and agrees with $B$ on $N$. This argument is smooth near the background. It fixes infinitesimal loop data at a point, without assuming equality on every finite loop around it.

| Dimension of the projection of $N$ on the screen | Free TT dimensions | Reason |
|---|---|---|
| 0 | 2 | The form already annihilates the normal. |
| 1 | 1 | Vanishing on one screen line gives one linear equation. |
| 2 | 0 | Vanishing of the full bilinear restriction kills the screen form. |

Retaining only directional scalar loads is a different test. For projected directions $(x,y)$ each fixed load imposes the row $(x^2-y^2,2xy)$ on $(u,v)$. The dimension left is two minus the rank of those rows. Perpendicular projected directions give dependent rows. Knowing both internal loop vectors would also fix the mixed Gram entry. The two tests cannot be exchanged.

## 6. Source boundaries and checks

- Frozen r19, chapter 32, §§32.213–217, 32.219–221, 32.225–228, 32.290–293 and 32.298–301. In the pinned chapter file 0032-C17.md see lines 3392–3457, 3486–3551, 3590–3663, 4434–4521 and 4559–4646. Equations (32.356–361) allow a proposed dependence of ER activation on directional loads. Equation (32.366) gives the type of a possible gravitational readout. Identical path transports alone do not establish identical activation rates, edge weights, chirality actions or readout.
- Frozen r19, chapter 1, (1.81–83), (1.130–131), (1.273), (1.277–280). The gravitational tests require the admitted sector, tensor generation, frame identification and a compatible evolution.
- Maintained GR QMO, canonical lines 53620–53683 and 54279–54315 for the already admitted gravitational mode and identity conditions. Lines 65230–65260, 65414–65417 and 65481–65541 distinguish the connection family, directional load, scalar one-form and spectral operator. The static family supplies no temporal equation for these variations.
- [Exact algebra checks](checks/check_curvature.py) cover the sphere moments, nonlinear Gram factors, tangent inverse, round family, loop restrictions, point and curve derivatives and the Chern–Simons variation identity. Smooth extension and the implicit-function argument are analytic proofs. The program does not simulate native ER activation.
