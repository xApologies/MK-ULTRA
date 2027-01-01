# Which chirality data can stabilize the Helicon?

**Result on the round Atlas comparison.** The previous uniform stability threshold is exact for *all* smooth connection changes at a fixed supplied section with zero current and constant isotropic response. A single orientation frame fails stationarity. Two frames work only under a strong relative orientation and amplitude condition. The orientation difference winds once, and the relative imbalance is either zero or a first spherical harmonic. If both frames can move freely, even this stable connection can become a saddle.

## 1. What the source specifies

References use the pinned r19 chapters and the canonical GR QMO under 05_Sources. Q denotes QMO line numbers. Use the normalizations of 08_Roadmap/forward/atlas.md and persistence.md.

| Record | Consequence |
|---|---|
| Q 56303–56327, r19 (7.7–8), Nature lines 532 and 571–573 | The persistence aggregate, inheritance of organizational chirality and read-only access to inherited chirality on the R stages are distinct conditions. Changing an exposed readout can leave the seed untouched. The aggregate supplies no equality to a curvature energy. |
| Q 65833–65866 and 66150–66166 | Primitive orientation is in $SO(3)$ in the stated branch. It is a separate slot from $\chi_i$. Transport of a full frame on every edge would make every loop trivial. |
| r19 (32.161–168), (32.238), (32.295) | The address section $\chi_3$ is supplied. A compatible connection, norm and map to Helicon orientation are required. The functional is a candidate. |
| r19 §§32.213–217, (32.301–307), Q 65230–65243, 65530–65559 | The $SU(2)$ connection is a comparison. The structural winding slot, ordinary one-form and this connection do not come with an identification. |

We test whether supplied chirality can support the candidate connection by itself. The frame cases below describe possible extractions from orientation data. Their multiplicity, weights and smooth interpolation are **not** inferred from the primitive tuple. No frame is changed to improve the answer in a read-only stage.

## 2. A test for any supplied section

Use a round $S^3$ of radius $R$, $s=2/R$, $K=R^{-2}$, $[T_i,T_j]=\epsilon_{ij\ell}T_\ell$, orthonormal generators and left coframe $e^i$. Then $\theta=sT_i e^i$, $A_*=\theta/2$ and $*F_*=-K I$. Identify an adjoint-valued one-form with a matrix whose row is the internal index and column is the orthonormal form index. The adjoint connection at $A_*$ agrees with Levi-Civita because both differentiate the left frame with coefficients $(s/2)\epsilon_{ij\ell}$. In particular $*F_*$ is parallel and $D_*^*F_*=0$.

Fix $\eta$ and $\chi=\chi_3$ and vary $A$ independently through smooth connections, as a test of (32.295). Take $a>0$, $b\ge0$ and a real orthogonal or unitary action with infinitesimal representation $\rho$. Define
$$
J_{ai}=\operatorname{Re}\langle \rho(T_a)\chi,D_{*,i}\chi\rangle,\qquad
G_{ab}=\operatorname{Re}\langle \rho(T_a)\chi,\rho(T_b)\chi\rangle .
$$
The derivative in direction $Y$ is $2b\int J:Y$. For $b>0$ stationarity is equivalent to $J=0$ pointwise by localization. A zero integrated trace checks only one variation. This is a test on the full variation domain. An imposed relation among the inputs changes the test.

Three exclusions follow.

* If $D_*\chi=0$, its curvature annihilates $\chi$. The three independent curvature values span the algebra, so $G=0$. Smoothly acted-on discrete labels alone also give $G=0$ since the group is connected. Neither can stabilize the unrestricted scalar direction.
* For a single real adjoint vector, the three vectors $\rho(T_a)\chi$ span the tangent plane of its sphere at every nonzero value. For a single complex fundamental doublet they span the tangent three-plane of its real norm sphere. Indeed $T_a=-i\sigma_a/2$ there, with Pauli matrices $\sigma_a$, gives real Gram matrix $|\chi|^2 I/4$. Thus $J=0$ forces the normalized direction to be parallel wherever defined. Neither action has a nonzero invariant vector, contradicting the curvature test there. A smooth nonzero section cannot pass.
* For a supplied frame $U:S^3\to SO(3)$ use the action by left multiplication and the matrix norm from the sum of squared entries. All three tangent directions are again exhausted. Hence a single nonzero frame cannot pass either. A common local change of presentation of the frame and connection cannot remove a nonzero current.

## 3. Exact energy test for all finite connection changes

Suppose $J=0$. With $Y=A-A_*$, $L=*D_*$ on one-forms, $*(Y\wedge Y)=\operatorname{cof}Y$. Here cofactor means the matrix of signed minors, without transposing it. Expanding the original energy and integrating the linear curvature term to zero gives
$$
E(A)-E(A_*)=a\|LY+\operatorname{cof}Y\|_2^2+
\int \left[b\operatorname{tr}(Y^TGY)-2aK\operatorname{tr}(\operatorname{cof}Y)\right].
$$
Split $Y=y I+S+W$ into scalar, symmetric traceless and skew parts. Then
$$
\operatorname{tr}(\operatorname{cof}Y)=3y^2-\tfrac12|S|^2+\tfrac12|W|^2.
$$
If $bG\succeq 2aK I$ everywhere, the integral is at least $aK\int(3|S|^2+|W|^2)$. Equality of energies forces $Y=yI$. Now $L(yI)$ is skew because the identity tensor is parallel, and $\operatorname{cof}(yI)=y^2I$. Vanishing of their sum forces $y=0$. This proves a **strict global minimum for the connection with this section fixed**, even at equality.

Conversely $Y=tI$ gives a necessary condition $b\int\operatorname{tr}G\ge6aK\operatorname{Vol}(S^3)$. Thus for $G=M I$ with constant $M$ the exact criterion is
$$
\boxed{J=0,\qquad bM\ge 2a/R^2.}
$$
This reproduces the previous line threshold because $\|\rho(\theta)\chi\|^2_2=3s^2 M\operatorname{Vol}(S^3)$. A nonuniform $M$ leaves a gap between the mean necessary bound and pointwise sufficient bound. These coefficients are data to test. Assigning them from the threshold would be circular.

## 4. Two supplied frames, including unequal local amplitudes

Take $\chi=(r_1 U_1,r_2 U_2)$ with smooth positive amplitudes and frames as above. Identify $T_i$ with the matrix for $e_i\times$ in $\mathfrak{so}(3)$. Write $\alpha_j=-dU_j U_j^{-1}$ using this identification, $M_j=2r_j^2$, $M=M_1+M_2$, $\lambda=M_1/M$ and $f=2\lambda-1$. Orthogonality eliminates the cross terms with $dr_j$. Because the squared matrix norm of $[v]_\times$ is $2|v|^2$, the chirality term is
$$
b\sum_{j=1}^2\int(3|dr_j|^2+M_j|A-\alpha_j|^2).
$$
Each $\alpha_j$ is flat. Here $G=M I$ and $J=0$ is exactly $A_*=\lambda\alpha_1+(1-\lambda)\alpha_2$. The same criterion applies to two fundamental doublets of nonzero norm after using their unique unit $SU(2)$ frames, with $M_j=r_j^2/4$ for the spinor norm instead. A negative sign on a section leaves its current unchanged. Opposite signs alone do not supply cancellation.

### Complete classification of the frame pairs at stationarity

Let $D=\alpha_1-\alpha_2$, $v=\lambda(1-\lambda)$, and $[u]_\times x=u\times x$. Flatness of $\alpha_1=A_*+(1-\lambda)D$ and $\alpha_2=A_*-\lambda D$ is equivalent to
$$
K I=D[\nabla\lambda]_\times+v\operatorname{cof}D,\qquad
LD=f\operatorname{cof}D .
$$
Indeed subtraction yields the second equation. The weighted sum uses $*(d\lambda\wedge D)=-D[\nabla\lambda]_\times$. Multiplying the first equation on the right by $D^T$ shows that the symmetric part of $D$ is scalar. Put $D=dI+[w]_\times$. Its cofactor is $d^2 I+d[w]_\times+ww^T$. Substitution yields
$$
w=-\nabla\lambda/v=-2\nabla f/(1-f^2),\qquad
d^2+|w|^2=K/v .
$$
For detail, the symmetric part gives a scalar times $I$ equal to $\operatorname{sym}[(\nabla\lambda+v w)w^T]$. Rank at most two makes the scalar zero, and $w\ne0$ forces $\nabla\lambda+v w=0$. When $w=0$ the equation itself gives $vd^2=K$ and $\nabla\lambda=0$.

In the invariant frame the second equation uses
$$
(LD)_{ai}= -[\nabla d]_{\times,ai}+\delta_{ai}\operatorname{div} w-\nabla_a w_i.
$$
Its trace gives $2\operatorname{div}w=f(3d^2+|w|^2)$. Inserting the previous two identities cancels all gradient squares, giving $\Delta f=-3K f$ with the divergence-of-gradient sign. This forces $\nabla^2 f=-K f g$. Indeed integrating by parts and commuting derivatives gives $\int |\nabla^2f|^2=\int[(\Delta f)^2-2K|\nabla f|^2]$, which makes the squared norm of $\nabla^2 f+Kfg$ integrate to zero. Along geodesics this second derivative equation determines $f$ by one value and one gradient, exactly as for the restrictions of linear functions on the ambient $\mathbb R^4$. Thus $f$ is a first harmonic or zero. Put $c=\max |f|<1$. Since $|\nabla f|^2=K(c^2-f^2)$, the answer is
$$
\boxed{D=dI+[w]_\times,\quad
d=\pm\frac{2\sqrt K\sqrt{1-c^2}}{1-f^2},\quad w=\frac{-2\nabla f}{1-f^2}.}
$$
Both signs work. The skew equation is $-\nabla d=fdw$, and the symmetric equation follows by substituting $\nabla^2 f=-Kfg$. This proves sufficiency. Each flat form integrates to a frame on the simply connected sphere by path-independent parallel transport, unique up to a constant right rotation.

**Consequence for inherited orientation.** Constant relative weights force $f=0$. The two pure connections are exactly $0,\theta$ in either order, with equal amplitudes. In one order their frames are constant and $\operatorname{Ad}_{g^{-1}}$ up to right rotations, where $g$ is the point of $SU(2)$. Shrinking $f$ continuously to zero in the displayed family preserves flatness of both pure connections. Their normalized frames vary continuously by the transport equation. Consequently the relative frame $U_1^{-1}U_2$ always lifts to a map $S^3\to SU(2)$ of degree $+1$ or $-1$. Inversion is quaternion conjugation, reversing three real coordinates. Constant rotations do not change degree. A relative frame in the trivial homotopy class therefore fails. This is a test of an extracted pair on the full round domain. Identification with the structural $W_H$ requires its own map.

## 5. Why the fixed-section condition matters

For comparison only, allow the constant-amplitude balanced pair and $A$ to deform together. Assume the potential integral is unchanged by these frame changes and the profile stays fixed. The balanced point is stationary in the frames too. An infinitesimal frame change gives $\delta\alpha_j=-D_{\alpha_j}\varphi_j$, whose integrated pairing with $A_*-\alpha_j=\pm\theta/2$ vanishes by zero divergence of the invariant frame and the bracket of each generator with itself.

Let $\Phi_t$ be the flow of the gradient of a nonzero first harmonic. Its Hessian above shows it is conformal with $\Phi_t^*g=\ell_t^2 g$, $\ell_0=1$ and nonconstant $\sigma=\dot\ell_0$. Pull back the frames and connection together while keeping the reference metric fixed. Since the curvature is a two-form and the derivative a one-form, the varying energy is
$$
3aK^2\int\ell_t^4+3bMK\int\ell_t^2.
$$
The volume identity $\int\ell_t^3=\operatorname{Vol}(S^3)$ makes the second derivative of $\int\ell_t^p$ equal to $p(p-3)\int\sigma^2$ at zero. The second variation is therefore $6K(2aK-bM)\int\sigma^2$. Above the frozen threshold it is negative. Below the threshold the earlier scalar direction already decreases the energy.

At equality, also vary $A$ as $\Phi_t^*(A_*+zY)$. The chirality energy has zero $z$ derivative at $z=0$ for all $t$ by balance. Changing variables in the curvature energy leaves the factor $\ell_t\circ\Phi_t^{-1}$. Its mixed derivative gives
$$
2a\int \sigma\langle F_*,D_*Y\rangle
=-2a\int\langle\iota_{\nabla\sigma}F_*,Y\rangle .
$$
Choosing $Y=\iota_{\nabla\sigma}F_*$ makes it nonzero. A symmetric two-direction Hessian with a zero diagonal and nonzero off-diagonal entry is indefinite. Thus no choice of the positive weights gives a local minimum in this enlarged variation domain. This exclusion does not apply when inherited chirality is fixed or when a potential or an admission constraint changes the variation.

## 6. What to measure

For an actual supplied branch, first determine which portion of the section is fixed, which orientation values are only readouts, and which local variations are admitted. Compute $J,G$ before evaluating the stability bound. For a two-frame interpretation the relative winding and amplitude equations are falsifiable prerequisites. A fixed winding alone does not forbid the conformal deformation. None of these static results supplies a time evolution or a physical clock.

The accompanying check verifies the exact algebra underlying the energy identity, classification, harmonic cancellation and conformal Hessian. The continuum claims use the arguments above.

## 7. Which changes can drive a transverse traceless response?

Hold the base geometry fixed, and regard the supplied sections as labels of nearby comparison problems. This compares extracted inputs. It does not authorize rewriting inherited chirality. In the frame case the center $\bar A=\sum_j\lambda_j\alpha_j$ of the quadratic penalty is the only linear forcing at $A_*=\bar A$. Changes of the overall $M$ multiply a zero residual there. A nonconstant background $M$ can still mix sectors in the response operator.

### Every classified pair has zero projected drive for uniform total weight

For infinitesimal frame rotations $\delta U_j=\varphi_j U_j$ let $\bar\varphi=\lambda\varphi_1+(1-\lambda)\varphi_2$ and $\psi=\varphi_1-\varphi_2$. From $\delta\alpha_j=-D_{\alpha_j}\varphi_j$ one obtains
$$
\delta\bar A=-D_*\bar\varphi+\delta\lambda D+
\psi(\nabla\lambda)^T-v[D,\psi].
$$
The first term pairs to zero with every transverse traceless tensor by integration by parts. The second is a scalar plus a skew matrix. In column $i$ the bracket is
$$
[D_i,\psi]=d e_i\times\psi+e_i(w\cdot\psi)-w\psi_i .
$$
Because $vw=-\nabla\lambda$, the last two terms of the variation together have zero symmetric traceless part. Thus $\delta\bar A$ has zero transverse traceless projection, even for nonconstant $f$. With uniform background $M$ the drive $bM\delta\bar A$ also has zero projection.

### A rational four-frame sector with full linear drive

For the full homogeneous rank proof and the separate equal-weight construction, see [the forward response](../join/frames.md). The following alternative uses rational rotation coefficients in the invariant frame. There is a positive comparison using the three axes of the invariant frame and their orientation-preserving sign reversals. Choose $U_j=R_j\operatorname{Ad}_{g^{-1}}$ for constant rotations, so $\alpha_j=R_j\theta$. Let $R_0=I$ and $R_i=2e_i e_i^T-I$ for $i=1,2,3$. Stationarity demands $\sum\lambda_j R_j=I/2$ with $\sum\lambda_j=1$. For these rotations the unique answer is
$$
(\lambda_0,\lambda_1,\lambda_2,\lambda_3)=(5,1,1,1)/8 .
$$
The ratios are necessary for this comparison. A physical extraction must yield them independently. No value is assigned to $M$, $a$ or $b$.

In fact this cardinality is minimal **among constant rotations of the same winding frame**. Represent each rotation by a unit quaternion $(u,x)$. Its matrix is $(2u^2-1)I+2xx^T+2u[x]_\times$. The trace fixes the weighted mean of $u^2$ at $5/8$. The skew part forces the mean of $ux$ to vanish. The symmetric part fixes the mean of $xx^T$ at $I/8$. The four-dimensional second moment has rank four, requiring at least four positive terms. This argument does not classify arbitrary triples of spatially varying frames. In contrast to the pair in §4, here the relative frames have zero winding.

For a desired **test direction** $Z$ of the center in units of $s$, write $Z$ symmetric traceless. Take normalized weight variations $\delta\lambda_i=Z_{ii}/2$ and $\delta\lambda_0=0$. They sum to zero. For each $i$ let $p_i$ be column $i$ of the off-diagonal part of $Z$. Take
$$
\varphi_i=\frac{e_i\times p_i}{2\lambda_i},\qquad
\varphi_0=-\frac{\sum_{i=1}^3 \lambda_i\varphi_i}{\lambda_0}.
$$
The derivative terms cancel identically because the unperturbed weights are constant and $\sum\lambda_j\varphi_j=0$. The remaining sum is
$$
\frac{\delta\bar A}{s}=\sum_j\delta\lambda_j R_j+
\sum_{i=1}^3\lambda_i[\varphi_i]_\times(R_i-I)=Z.
$$
Indeed $R_i-I=2e_i e_i^T-2I$ and $\sum_i e_i\times p_i=0$ by symmetry, so the skew remainder vanishes. These formulas work for smooth spatially varying directions. The derivative is realized by frame exponentials and sufficiently small changes of positive weights at fixed $M$. This proves surjectivity onto the tested directions, including both transverse traceless patterns. The inverse calculation tests capacity and supplies no native selection of $Z$. It needs independently allowed differences of exposed amplitudes and orientations. If both are frozen there is no such forcing.

## 8. Exact finite changes with fixed frames and variable exposure

Allow the full set $\mathcal R$ of 24 proper signed permutations of the three invariant axes. These are rational rotations of the type used in Q 65833. Using the entire set is a comparison choice, not an assertion of its availability. Hold **all** frames $U_Q=Q\operatorname{Ad}_{g^{-1}}$ fixed. Suppose the normalized exposure weights can change independently subject to positivity and unit sum, with constant total $M$. This requires a specific readout that need not be available. In particular, varying the weights of an inherited section is forbidden when the weights are themselves protected.

The matrix entries satisfy
$$
\sum_{Q\in\mathcal R}Q=0,\qquad
\sum_{Q\in\mathcal R}Q_{ij}Q_{mn}=8\delta_{im}\delta_{jn}.
$$
Distinct rows or columns cancel under a proper sign change and any one entry is nonzero in eight matrices. The uniform mean is zero. Mixing it with the identity point mass to obtain half the identity forces equal parts of these two distributions. The unique correction in the span of the matrix entries that adds a prescribed center change $sX$ follows directly from the second identity:
$$
\lambda_Q=\tfrac12\mathbf1_{Q=I}+\tfrac1{48}+\tfrac18\operatorname{tr}(X^T Q),
\qquad
\bar A=s\sum_Q\lambda_Q Q=A_*+sX.
$$
This works for any smooth matrix field satisfying $\max_{p,Q}|\operatorname{tr}(X(p)^T Q)|<1/6$, which suffices for positive weights. The gradients of the frame amplitudes contribute an additive term independent of the trial connection. Other distributions can have the same mean.

**A nonlinear conditional consequence.** If $bM>2aK$, every smooth connection $A$ sufficiently close to $A_*$ in two derivatives is the unique global minimizer for *some* exposure in this test. Compute the required center
$$
\bar A=A+\frac{a}{bM}D_A^*F_A .
$$
This is a connection since the second term transforms tensorially. It is close enough to the midpoint for the preceding formula and makes the first variation vanish. Expanding about this stationary point, the only potentially adverse term beyond the nonnegative square and $bM\|Y\|_2^2$ is $2a\int\langle *F_A,\operatorname{cof}Y\rangle$. Its absolute value is at most $2a\sup_p\|*F_A(p)\|_{\rm op}\|Y\|_2^2$. Indeed the sum of singular values of the cofactor is the sum of the three pairwise products of the singular values of $Y$, bounded by their sum of squares. At the midpoint the operator norm of $*F_A$ is $K$. Continuity gives strict positivity of the energy difference for $Y\ne0$ in the stated neighborhood.

See [the stability proof](../join/stability.md) for the nonlinear equation, the curvature bound and local solvability from supplied data. The forward test on **actual data** evaluates the mean from supplied exposures and checks the displayed stationarity and curvature bounds. The construction above proves capacity by inversion. Choosing exposures from a desired gravitational wave would give no independent derivation of that wave.
